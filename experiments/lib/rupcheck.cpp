// rupcheck: a small forward RUP (reverse unit propagation) proof checker.
//
//   rupcheck formula.cnf proof.drat      exit 0 and print "VERIFIED" iff the
//                                        proof establishes unsatisfiability
//
// Every lemma in the proof must be a RUP consequence of the clauses seen so
// far: assuming all its literals false, unit propagation reaches a conflict.
// A RUP lemma is logically implied by the current clause set, so by induction
// every accepted lemma is implied by the input formula.  The formula is
// declared unsatisfiable only when unit propagation on (formula + accepted
// lemmas) with no assumptions yields a conflict.
//
// Deletion lines ("d ...") are ignored.  That is sound for RUP checking,
// because keeping extra implied clauses can never make a non-implied lemma
// pass.  RAT lemmas are NOT supported: a lemma that is not RUP is rejected.
//
// This checker shares no code with the SAT solver whose output it checks.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

static vector<vector<int>> clauses;
static vector<vector<int>> watches;
static vector<signed char> val;
static vector<int> trail;
static size_t qhead = 0;
static bool top_conflict = false;

static inline int code(int lit) { return lit > 0 ? 2 * lit : -2 * lit + 1; }
static inline int value(int lit) {
  int v = val[abs(lit)];
  return lit > 0 ? v : -v;
}
static inline void assign(int lit) {
  val[abs(lit)] = lit > 0 ? 1 : -1;
  trail.push_back(lit);
}
static void ensure_var(int v) {
  if ((size_t)v >= val.size()) {
    val.resize(v + 1, 0);
    watches.resize(2 * v + 2);
  }
}

// Returns true iff a conflict is found.
static bool propagate() {
  while (qhead < trail.size()) {
    int fl = -trail[qhead++];  // literal that just became false
    vector<int>& ws = watches[code(fl)];
    size_t i = 0, j = 0;
    for (; i < ws.size(); ++i) {
      int ci = ws[i];
      vector<int>& c = clauses[ci];
      if (c[0] == fl) swap(c[0], c[1]);
      if (value(c[0]) == 1) { ws[j++] = ci; continue; }
      bool moved = false;
      for (size_t k = 2; k < c.size(); ++k) {
        if (value(c[k]) != -1) {
          swap(c[1], c[k]);
          watches[code(c[1])].push_back(ci);
          moved = true;
          break;
        }
      }
      if (moved) continue;
      ws[j++] = ci;
      if (value(c[0]) == -1) {
        for (++i; i < ws.size(); ++i) ws[j++] = ws[i];
        ws.resize(j);
        return true;
      }
      assign(c[0]);
    }
    ws.resize(j);
  }
  return false;
}

// Add a clause at top level (no assumptions active, propagation complete).
static void add_clause(vector<int> c) {
  if (top_conflict) return;
  sort(c.begin(), c.end());
  c.erase(unique(c.begin(), c.end()), c.end());
  for (int l : c) ensure_var(abs(l));
  for (size_t i = 0; i + 1 < c.size(); ++i)
    for (size_t k = i + 1; k < c.size(); ++k)
      if (c[i] == -c[k]) return;  // tautology
  size_t nonfalse = 0;
  for (size_t i = 0; i < c.size(); ++i) {
    if (value(c[i]) == 1) return;  // permanently satisfied
    if (value(c[i]) == 0) swap(c[nonfalse++], c[i]);
  }
  if (nonfalse == 0) { top_conflict = true; return; }
  if (nonfalse == 1) {
    assign(c[0]);
    if (propagate()) top_conflict = true;
    return;
  }
  int ci = (int)clauses.size();
  watches[code(c[0])].push_back(ci);
  watches[code(c[1])].push_back(ci);
  clauses.push_back(c);
}

// Is the lemma a RUP consequence of the current clause set?
static bool rup(const vector<int>& lemma) {
  if (top_conflict) return true;
  for (int l : lemma) ensure_var(abs(l));
  size_t base = trail.size();
  bool ok = false;
  for (int l : lemma) {
    int v = value(l);
    if (v == 1) { ok = true; break; }  // already implied at top level
    if (v == 0) assign(-l);
  }
  if (!ok) ok = propagate();
  while (trail.size() > base) {
    val[abs(trail.back())] = 0;
    trail.pop_back();
  }
  qhead = base;
  return ok;
}

int main(int argc, char** argv) {
  if (argc != 3) {
    fprintf(stderr, "usage: rupcheck formula.cnf proof.drat\n");
    return 2;
  }
  ifstream cnf(argv[1]);
  if (!cnf) { fprintf(stderr, "cannot open %s\n", argv[1]); return 2; }
  string line;
  long ninput = 0;
  while (getline(cnf, line)) {
    if (line.empty() || line[0] == 'c' || line[0] == 'p') continue;
    istringstream is(line);
    vector<int> c;
    int l;
    bool terminated = false;
    while (is >> l) {
      if (l == 0) { terminated = true; break; }
      c.push_back(l);
    }
    if (!terminated) { fprintf(stderr, "malformed clause line\n"); return 2; }
    add_clause(c);
    ++ninput;
  }
  ifstream proof(argv[2]);
  if (!proof) { fprintf(stderr, "cannot open %s\n", argv[2]); return 2; }
  long nlemma = 0;
  while (getline(proof, line)) {
    if (line.empty() || line[0] == 'c') continue;
    if (line[0] == 'd') continue;  // deletions ignored (sound for RUP)
    istringstream is(line);
    vector<int> c;
    int l;
    bool terminated = false;
    while (is >> l) {
      if (l == 0) { terminated = true; break; }
      c.push_back(l);
    }
    if (!terminated) { fprintf(stderr, "malformed proof line\n"); return 2; }
    ++nlemma;
    if (!rup(c)) {
      printf("FAILED: lemma %ld is not RUP\n", nlemma);
      return 1;
    }
    add_clause(c);
  }
  if (top_conflict) {
    printf("VERIFIED unsat (%ld input clauses, %ld lemmas)\n", ninput, nlemma);
    return 0;
  }
  printf("FAILED: proof does not derive a conflict (%ld lemmas)\n", nlemma);
  return 1;
}
