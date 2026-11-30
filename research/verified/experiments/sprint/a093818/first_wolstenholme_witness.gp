\\ First locate the least n >= p with p dividing the harmonic numerator.
firstindex(p) = {
  my(h = Mod(0, p^2), residues = vector(p));
  for(i = 1, p-1, h += 1/Mod(i, p^2); residues[i+1] = lift(h));
  for(m = 1, p-1,
    if(residues[m+1] % p == 0,
      for(r = 0, p-1,
        if((residues[m+1]/p + residues[r+1]) % p == 0, return(p*m+r))
      )
    )
  );
  error("no index in this range")
}
\\ Accumulate blocks separately to bound working storage at this index.
hsum(lo, hi) = {
  if(hi-lo < 64, return(sum(i=lo,hi,1/i)));
  my(mid=(lo+hi)\2);
  return(hsum(lo,mid) + hsum(mid+1,hi))
}
{my(p=16843, n=firstindex(p)); print("first candidate n=",n); my(h=hsum(1,n)); print("numerator mod p^2=",numerator(h)%p^2); print("actual factorial gcd=",gcd(numerator(h),n!))}
