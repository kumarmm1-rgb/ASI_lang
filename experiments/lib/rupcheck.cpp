// rupcheck: a small forward RUP (reverse unit propagation) proof checker.
//
//   rupcheck formula.cnf proof.drat      exit 0 and print "VERIFIED" only if
//                                        the proof establishes unsatisfiability
//
// Input format: DIMACS CNF (clauses may span lines); proof in textual DRAT
// with one lemma per line.  Malformed input is rejected with exit code 2.
// History: session 1 review found that an earlier line-oriented reader could
// accept a satisfiable multi-line CNF; this reader replaces it.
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

// Read a DIMACS CNF as a token stream: clauses may span lines and several
// clauses may share a line.  Comment lines start with 'c'.  The "p cnf V C"
// header is required, and the number of clauses read must equal C.
// Literals must satisfy 1 <= |lit| <= V.
static bool read_cnf(const char* path, long& nclauses) {
  ifstream in(path);
  if (!in) { fprintf(stderr, "cannot open %s\n", path); return false; }
  string line, body;
  long hv = -1, hc = -1;
  while (getline(in, line)) {
    size_t p = line.find_first_not_of(" \t\r");
    if (p == string::npos || line[p] == 'c') continue;
    if (line[p] == 'p') {
      istringstream is(line.substr(p + 1));
      string fmt;
      if (!(is >> fmt >> hv >> hc) || fmt != "cnf" || hv < 0 || hc < 0) {
        fprintf(stderr, "malformed header\n");
        return false;
      }
      continue;
    }
    body += line;
    body += ' ';
  }
  if (hv < 0) { fprintf(stderr, "missing p cnf header\n"); return false; }
  if (hv > (1 << 28)) { fprintf(stderr, "too many variables\n"); return false; }
  istringstream is(body);
  long l;
  vector<int> c;
  nclauses = 0;
  while (is >> l) {
    if (l == 0) { add_clause(c); c.clear(); ++nclauses; continue; }
    if (labs(l) > hv) { fprintf(stderr, "literal %ld out of range\n", l); return false; }
    c.push_back((int)l);
  }
  if (!is.eof()) { fprintf(stderr, "non-numeric token in CNF\n"); return false; }
  if (!c.empty()) { fprintf(stderr, "unterminated final clause\n"); return false; }
  if (nclauses != hc) {
    fprintf(stderr, "header declares %ld clauses, file has %ld\n", hc, nclauses);
    return false;
  }
  ensure_var((int)hv);
  return true;
}

int main(int argc, char** argv) {
  if (argc != 3) {
    fprintf(stderr, "usage: rupcheck formula.cnf proof.drat\n");
    return 2;
  }
  long ninput = 0;
  if (!read_cnf(argv[1], ninput)) return 2;
  ifstream proof(argv[2]);
  if (!proof) { fprintf(stderr, "cannot open %s\n", argv[2]); return 2; }
  string line;
  long nlemma = 0;
  while (getline(proof, line)) {
    if (line.empty() || line[0] == 'c') continue;
    if (line[0] == 'd') continue;  // deletions ignored (sound for RUP)
    // Each proof line must hold exactly one lemma terminated by 0.
    istringstream is(line);
    vector<int> c;
    long l;
    bool terminated = false;
    while (is >> l) {
      if (l == 0) { terminated = true; break; }
      if (labs(l) > (1L << 28)) { fprintf(stderr, "literal out of range in proof\n"); return 2; }
      c.push_back((int)l);
    }
    string rest;
    if (!terminated || (is >> rest)) { fprintf(stderr, "malformed proof line %ld\n", nlemma + 1); return 2; }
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
