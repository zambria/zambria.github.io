BEGIN { fm_count = 0; print "<div class=\"texto\">" }
function boldify(s,   out, line, p, b) {
  out = ""; line = s; b = 0;
  while ((p = index(line, "**")) > 0) {
    out = out substr(line, 1, p - 1);
    out = out (b ? "</strong>" : "<strong>");
    b = !b;
    line = substr(line, p + 2);
  }
  return out line;
}
/^---$/ { fm_count++; next; }
fm_count == 1 { next; }
/^# / {
  t = substr($0, 3);
  if (match(t, /: 18h30/)) {
    print "<h1>" substr(t, 1, RSTART - 1) "</h1>";
    print "<h2>" substr(t, RSTART + 2) "</h2>";
  } else {
    print "<h1>" t "</h1>";
  }
  next;
}
/^## / { print "<div class=\"cap-paragrafo\">" boldify($0) "</div>"; next; }
/^$/ { next; }
{ print "<div class=\"cap-paragrafo\">" boldify($0) "</div>"; }
END { print "</div>" }
