\\ Enumerate by exponent. The first feasible length never decreases with s.
check(D) = {
  my(d = 10, upper = 10^10, s = 1, count = 0, hits = [1]);
  for(j = 2, min(D, 9),
    for(e = 1, 9*j,
      my(v = j^e);
      if(10^(j-1) <= v && v < 10^j,
        count++;
        if(sumdigits(v) == e, hits = concat(hits, [v])))
    )
  );
  while(d <= D,
    while(d <= D && d^s >= upper, d++; upper *= 10);
    my(j = d, lower = upper \ 10);
    while(j <= D,
      my(v = j^s);
      if(v < lower, break);
      count++;
      if(v % 9 == s % 9 && sumdigits(v) == s, hits = concat(hits, [v]));
      j++; lower *= 10
    );
    s++
  );
  print("lengths=1..", D, " size_candidates(d>=2)=", count, " fixed=", hits);
}
check(100000)
