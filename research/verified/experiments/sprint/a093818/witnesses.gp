\\ Try the two classical indices for each p. Compute the actual sequence term.
term(n) = gcd(numerator(harmonic(n)), n!);
forprime(p = 3, 997, {my(n = if(p == 3, 7, p*(p-1))); print(p, " ", n, " ", term(n))})
{my(p = 16843, h = harmonic(p-1)); print("obstruction prime=", isprime(p), " H_(p-1) numerator mod p^3=", numerator(h) % p^3, " denominator coprime=", gcd(denominator(h), p) == 1)}
