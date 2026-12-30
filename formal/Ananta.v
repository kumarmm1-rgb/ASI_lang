(* ANANTA -- machine-checked foundational lemmas (Coq 8.18, standard library only).

   What is proved here
   -------------------
   1. resolution_sound      the resolution rule preserves satisfying assignments
   2. refutes_sound         a checked resolution refutation implies unsatisfiability
   3. sat_bf_correct        exhaustive search over 2^n assignments decides SAT
      all_assignments_length  ... and that search space has exactly 2^n elements
   4. normalize_correct     L-003: any Boolean chain can be rewritten, gate by gate,
      normalize_normal      into a chain of "normal" operations (op 0 0 = 0) that
                            computes every node XOR its value on the all-zero input

   What is NOT proved here
   -----------------------
   Nothing about running time.  These are correctness statements only.  No
   statement in this file bears on whether P = NP.
*)

Require Import List Bool Arith Lia.
Import ListNotations.

(* ------------------------------------------------------------------ *)
(** * 1. CNF formulas and their semantics *)

Record lit := mkLit { lvar : nat; lsign : bool }.   (* lsign = true: positive literal *)
Definition clause := list lit.
Definition cnf := list clause.
Definition assignment := nat -> bool.

Definition eval_lit (a : assignment) (l : lit) : bool := Bool.eqb (a (lvar l)) (lsign l).
Definition eval_clause (a : assignment) (c : clause) : bool := existsb (eval_lit a) c.
Definition eval_cnf (a : assignment) (f : cnf) : bool := forallb (eval_clause a) f.

Definition satisfiable (f : cnf) : Prop := exists a, eval_cnf a f = true.

(* ------------------------------------------------------------------ *)
(** * 2. Resolution *)

Definition neg (l : lit) : lit := mkLit (lvar l) (negb (lsign l)).
Definition lit_eqb (l1 l2 : lit) : bool :=
  Nat.eqb (lvar l1) (lvar l2) && Bool.eqb (lsign l1) (lsign l2).
Definition remove_lit (l : lit) (c : clause) : clause :=
  filter (fun l' => negb (lit_eqb l l')) c.

(** Resolvent of [c] and [d] on pivot [l]: (c minus l) union (d minus not-l). *)
Definition resolvent (c d : clause) (l : lit) : clause :=
  remove_lit l c ++ remove_lit (neg l) d.

Lemma lit_eqb_true : forall l1 l2, lit_eqb l1 l2 = true -> l1 = l2.
Proof.
  intros [v1 s1] [v2 s2]; unfold lit_eqb; simpl; intro H.
  apply andb_true_iff in H; destruct H as [Hv Hs].
  apply Nat.eqb_eq in Hv; apply Bool.eqb_prop in Hs; subst; reflexivity.
Qed.

Lemma eval_neg : forall a l, eval_lit a (neg l) = negb (eval_lit a l).
Proof.
  intros a [v s]; unfold eval_lit, neg; simpl.
  destruct (a v), s; reflexivity.
Qed.

(** If a clause is true and its literal [l] is false, the clause stays true without [l]. *)
Lemma remove_false_lit : forall a l c,
  eval_clause a c = true -> eval_lit a l = false -> eval_clause a (remove_lit l c) = true.
Proof.
  intros a l c Hc Hl; unfold eval_clause in *.
  apply existsb_exists in Hc; destruct Hc as [x [Hin Hx]].
  apply existsb_exists; exists x; split; [| exact Hx].
  unfold remove_lit; apply filter_In; split; [exact Hin |].
  destruct (lit_eqb l x) eqn:E; [| reflexivity].
  apply lit_eqb_true in E; subst; congruence.
Qed.

Theorem resolution_sound : forall a c d l,
  eval_clause a c = true -> eval_clause a d = true ->
  eval_clause a (resolvent c d l) = true.
Proof.
  intros a c d l Hc Hd; unfold resolvent, eval_clause.
  rewrite existsb_app; apply orb_true_iff.
  destruct (eval_lit a l) eqn:E.
  - right; apply remove_false_lit; [exact Hd |].
    rewrite eval_neg, E; reflexivity.
  - left; apply remove_false_lit; assumption.
Qed.

(** A refutation is a list of steps; each step resolves two clauses already in
    the database and appends the resolvent.  Out-of-range indices are ignored. *)
Record step := mkStep { s1 : nat; s2 : nat; spivot : lit }.

(** A step is applied only if the pivot occurs positively in the first clause
    and negatively in the second, so [refutes] accepts exactly genuine
    resolution refutations (session-1 review: an earlier version did not check
    the pivot, which was sound but accepted non-resolution steps). *)
Definition apply_step (db : cnf) (s : step) : cnf :=
  match nth_error db (s1 s), nth_error db (s2 s) with
  | Some c, Some d =>
      if existsb (lit_eqb (spivot s)) c && existsb (lit_eqb (neg (spivot s))) d
      then db ++ [resolvent c d (spivot s)]
      else db
  | _, _ => db
  end.

Definition run (f : cnf) (p : list step) : cnf := fold_left apply_step p f.

Definition is_empty (c : clause) : bool := match c with [] => true | _ => false end.

(** The checker: replay the steps and look for the empty clause. *)
Definition refutes (f : cnf) (p : list step) : bool := existsb is_empty (run f p).

Lemma eval_cnf_nth : forall a db i c,
  eval_cnf a db = true -> nth_error db i = Some c -> eval_clause a c = true.
Proof.
  intros a db i c H Hn; unfold eval_cnf in H.
  rewrite forallb_forall in H; apply H; eapply nth_error_In; eauto.
Qed.

Lemma apply_step_sound : forall a db s,
  eval_cnf a db = true -> eval_cnf a (apply_step db s) = true.
Proof.
  intros a db s H; unfold apply_step.
  destruct (nth_error db (s1 s)) as [c |] eqn:E1; [| exact H].
  destruct (nth_error db (s2 s)) as [d |] eqn:E2; [| exact H].
  destruct (existsb (lit_eqb (spivot s)) c && existsb (lit_eqb (neg (spivot s))) d);
    [| exact H].
  unfold eval_cnf; rewrite forallb_app; apply andb_true_iff; split; [exact H |].
  simpl; rewrite andb_true_r.
  apply resolution_sound; eapply eval_cnf_nth; eauto.
Qed.

Lemma run_sound : forall a p db,
  eval_cnf a db = true -> eval_cnf a (run db p) = true.
Proof.
  intros a p; induction p as [| s p IH]; intros db H; simpl; [exact H |].
  apply IH; apply apply_step_sound; exact H.
Qed.

Theorem refutes_sound : forall f p, refutes f p = true -> ~ satisfiable f.
Proof.
  intros f p Href [a Ha]; unfold refutes in Href.
  apply existsb_exists in Href; destruct Href as [c [Hin Hc]].
  destruct c; [| discriminate].
  pose proof (run_sound a p f Ha) as Hrun.
  unfold eval_cnf in Hrun; rewrite forallb_forall in Hrun.
  specialize (Hrun [] Hin); simpl in Hrun; discriminate.
Qed.

(* ------------------------------------------------------------------ *)
(** * 3. Exhaustive search decides satisfiability *)

Fixpoint all_assignments (n : nat) : list (list bool) :=
  match n with
  | 0 => [[]]
  | S k => map (cons false) (all_assignments k) ++ map (cons true) (all_assignments k)
  end.

Definition of_list (bs : list bool) : assignment := fun v => nth v bs false.

Definition sat_bf (n : nat) (f : cnf) : bool :=
  existsb (fun bs => eval_cnf (of_list bs) f) (all_assignments n).

(** Every variable occurring in [f] is below [n]. *)
Definition vars_below (n : nat) (f : cnf) : Prop :=
  forall c l, In c f -> In l c -> lvar l < n.

Lemma all_assignments_length : forall n, length (all_assignments n) = 2 ^ n.
Proof.
  induction n as [| n IH]; simpl; [reflexivity |].
  rewrite app_length, !map_length, IH; lia.
Qed.

Lemma all_assignments_complete : forall n bs, length bs = n -> In bs (all_assignments n).
Proof.
  induction n as [| n IH]; intros bs Hlen.
  - destruct bs; [left; reflexivity | discriminate].
  - destruct bs as [| b bs]; [discriminate |].
    simpl in Hlen; injection Hlen as Hlen.
    simpl; apply in_or_app.
    destruct b; [right | left]; apply in_map; apply IH; exact Hlen.
Qed.

Lemma of_list_agrees : forall (a : assignment) n v,
  v < n -> of_list (map a (seq 0 n)) v = a v.
Proof.
  intros a n v Hv; unfold of_list.
  rewrite (nth_indep _ false (a 0)) by (rewrite map_length, seq_length; exact Hv).
  rewrite map_nth, seq_nth by exact Hv; reflexivity.
Qed.

Lemma eval_cnf_ext : forall (a b : assignment) n f,
  vars_below n f -> (forall v, v < n -> a v = b v) -> eval_cnf a f = eval_cnf b f.
Proof.
  intros a b n f Hvars Hagree.
  assert (Hclause : forall c, (forall l, In l c -> lvar l < n) ->
                              eval_clause a c = eval_clause b c).
  { induction c as [| l c IH]; intros Hc; simpl; [reflexivity |].
    rewrite IH by (intros l' Hl'; apply Hc; right; exact Hl').
    unfold eval_lit; rewrite (Hagree (lvar l)) by (apply Hc; left; reflexivity).
    reflexivity. }
  unfold vars_below in Hvars.
  induction f as [| c f IH]; simpl; [reflexivity |].
  rewrite IH by (intros c' l Hc' Hl; apply (Hvars c' l); [right; exact Hc' | exact Hl]).
  rewrite (Hclause c) by (intros l Hl; apply (Hvars c l); [left; reflexivity | exact Hl]).
  reflexivity.
Qed.

Theorem sat_bf_correct : forall n f,
  vars_below n f -> (sat_bf n f = true <-> satisfiable f).
Proof.
  intros n f Hvars; split.
  - unfold sat_bf; intro H; apply existsb_exists in H.
    destruct H as [bs [_ Hbs]]; exists (of_list bs); exact Hbs.
  - intros [a Ha]; unfold sat_bf; apply existsb_exists.
    exists (map a (seq 0 n)); split.
    + apply all_assignments_complete; rewrite map_length, seq_length; reflexivity.
    + rewrite <- Ha; apply (eval_cnf_ext _ _ n); [exact Hvars |].
      intros v Hv; apply of_list_agrees; exact Hv.
Qed.

(* ------------------------------------------------------------------ *)
(** * 4. Boolean chains and the normalization lemma (L-003) *)

(** A gate reads two earlier nodes and applies an arbitrary binary operation. *)
Record gate := mkGate { gi : nat; gj : nat; gop : bool -> bool -> bool }.
Definition chain := list gate.

(** [eval_chain vals c]: starting from the node values [vals] (initially the
    inputs), append the value of each gate in turn. *)
Fixpoint eval_chain (vals : list bool) (c : chain) : list bool :=
  match c with
  | [] => vals
  | g :: c' =>
      eval_chain (vals ++ [gop g (nth (gi g) vals false) (nth (gj g) vals false)]) c'
  end.

(** Pointwise XOR of two value lists. *)
Fixpoint xorl (xs ys : list bool) : list bool :=
  match xs, ys with
  | x :: xs', y :: ys' => xorb x y :: xorl xs' ys'
  | _, _ => []
  end.

(** [normalize zs c]: [zs] holds the node values on the all-zero input.  Each
    gate's operation is conjugated by those constants. *)
Fixpoint normalize (zs : list bool) (c : chain) : chain :=
  match c with
  | [] => []
  | g :: c' =>
      let zi := nth (gi g) zs false in
      let zj := nth (gj g) zs false in
      let zt := gop g zi zj in
      mkGate (gi g) (gj g) (fun a b => xorb (gop g (xorb a zi) (xorb b zj)) zt)
        :: normalize (zs ++ [zt]) c'
  end.

Lemma nth_xorl : forall xs ys i,
  length xs = length ys ->
  nth i (xorl xs ys) false = xorb (nth i xs false) (nth i ys false).
Proof.
  induction xs as [| x xs IH]; intros ys i Hlen.
  - destruct ys; [| discriminate]. destruct i; reflexivity.
  - destruct ys as [| y ys]; [discriminate |].
    simpl in Hlen; injection Hlen as Hlen.
    destruct i; simpl; [reflexivity | apply IH; exact Hlen].
Qed.

Lemma xorl_app : forall xs ys x y,
  length xs = length ys -> xorl (xs ++ [x]) (ys ++ [y]) = xorl xs ys ++ [xorb x y].
Proof.
  induction xs as [| x0 xs IH]; intros ys x y Hlen.
  - destruct ys; [reflexivity | discriminate].
  - destruct ys as [| y0 ys]; [discriminate |].
    simpl in Hlen; injection Hlen as Hlen.
    simpl; rewrite IH by exact Hlen; reflexivity.
Qed.

Lemma xorb_cancel_r : forall a z, xorb (xorb a z) z = a.
Proof. destruct a, z; reflexivity. Qed.

(** Main statement.  [vals] are node values on some input, [zs] the node
    values on the all-zero input.  Running the normalized chain on the
    XOR-shifted values yields the XOR-shifted values of the original chain. *)
Theorem normalize_correct : forall c vals zs,
  length vals = length zs ->
  eval_chain (xorl vals zs) (normalize zs c) = xorl (eval_chain vals c) (eval_chain zs c).
Proof.
  induction c as [| g c IH]; intros vals zs Hlen; simpl; [reflexivity |].
  rewrite !nth_xorl by exact Hlen.
  rewrite !xorb_cancel_r.
  rewrite <- xorl_app by exact Hlen.
  apply IH; rewrite !app_length; simpl; lia.
Qed.

(** Every operation of a normalized chain maps (0,0) to 0. *)
Theorem normalize_normal : forall c zs,
  Forall (fun g => gop g false false = false) (normalize zs c).
Proof.
  induction c as [| g c IH]; intros zs; simpl; constructor.
  - simpl. apply xorb_nilpotent.
  - apply IH.
Qed.

(** Specialisation used by experiment E2: on the inputs themselves the shift
    is trivial, because every input is 0 on the all-zero assignment. *)
Lemma xorl_zeros : forall xs, xorl xs (repeat false (length xs)) = xs.
Proof.
  induction xs as [| x xs IH]; simpl; [reflexivity |].
  rewrite IH, xorb_false_r; reflexivity.
Qed.

Corollary normalize_inputs : forall c xs,
  let zeros := repeat false (length xs) in
  eval_chain xs (normalize zeros c) = xorl (eval_chain xs c) (eval_chain zeros c).
Proof.
  intros c xs zeros.
  rewrite <- (xorl_zeros xs) at 1.
  apply normalize_correct; unfold zeros; rewrite repeat_length; reflexivity.
Qed.

(** Non-vacuity check: {x0} and {not x0} are refuted in one step. *)
Example refutes_example :
  refutes [[mkLit 0 true]; [mkLit 0 false]] [mkStep 0 1 (mkLit 0 true)] = true.
Proof. reflexivity. Qed.

Print Assumptions resolution_sound.
Print Assumptions refutes_sound.
Print Assumptions sat_bf_correct.
Print Assumptions normalize_correct.
Print Assumptions normalize_normal.
Print Assumptions normalize_inputs.
