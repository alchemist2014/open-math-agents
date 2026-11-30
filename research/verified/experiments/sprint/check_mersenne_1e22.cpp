// Exhaustive A033093 certificate for exponents up to 10^22 coprime to 6.
// Uses 3-adic lifting first, followed by independent modular digit tests.
#include <limits>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using U64 = std::uint64_t;
using U128 = __uint128_t;


constexpr unsigned depth_limit = 40;
constexpr U64 first_large = 1024;
constexpr U128 exponent_limit = U128(100000000000ULL) * 100000000000ULL;

static void require(bool predicate, const char* message) {
    if (!predicate) throw std::runtime_error(message);
}

// All uses have an integer result below 2^64.
static U64 ipow(U64 base, unsigned exponent) {
    U128 result = 1;
    for (unsigned i = 0; i < exponent; ++i) {
        result *= base;
        require(result <= UINT64_MAX, "ipow overflow");
    }
    return static_cast<U64>(result);
}

static U64 mul_mod(U64 a, U64 b, U64 m) {
    return static_cast<U64>(U128(a) * b % m);
}

static U64 pow_mod(U64 base, U128 exponent, U64 modulus) {
    U64 result = 1;
    while (exponent) {
        if (exponent & 1) result = mul_mod(result, base, modulus);
        base = mul_mod(base, base, modulus);
        exponent >>= 1;
    }
    return result;
}

// For base 2^u*q^v, inspect position j-1 where v*j=d. If k>=u*j,
// M_k modulo (2^u*q^v)^j equals 2^(uj)*r-1 with
// r = 2^k * 2^(-uj) mod q^d (nonzero). Its digit vanishes exactly when
// r <= floor(q^(d-v)/2^u). The input k is large enough for the digit to exist.
struct DigitTest { U64 inverse, maximum; };

static std::vector<DigitTest> tests_at(unsigned q, unsigned d, unsigned max_u) {
    std::vector<DigitTest> result;
    const U64 modulus = ipow(q, d);
    for (unsigned v = 1; 2 * v <= d; ++v) {
        if (d % v) continue;
        for (unsigned u = 0; u <= max_u; ++u) {
            const U64 maximum = ipow(q, d-v) >> u;
            if (!maximum) continue;
            result.push_back({pow_mod((modulus+1)/2, u*(d/v), modulus), maximum});
        }
    }
    return result;
}

static bool has_zero(U64 power, U64 modulus, const std::vector<DigitTest>& tests) {
    for (const auto& test : tests)
        if (mul_mod(power, test.inverse, modulus) <= test.maximum) return true;
    return false;
}

struct Class { U64 exponent, power; };

static std::vector<Class> ternary_sieve(U64& period) {
    const U64 full = ipow(3, depth_limit);
    std::vector<Class> active = {{5, 32}};
    // The other reduced exponent, 1 mod 6, gives M_k = 1 mod 9.
    period = 6;
    for (unsigned d = 3; d <= depth_limit; ++d) {
        const U64 modulus = ipow(3, d);
        auto tests = tests_at(3, d, 15);
        const U64 factor = pow_mod(2, period, full);
        std::vector<Class> next;
        for (auto entry : active) {
            for (unsigned j = 0; j < 3; ++j) {
                if (!has_zero(entry.power % modulus, modulus, tests))
                    next.push_back({entry.exponent + j*period, entry.power});
                entry.power = mul_mod(entry.power, factor, full);
            }
        }
        active.swap(next);
        period *= 3;
        if (d == 20) require(active.size() == 650, "depth 20 cross-check");
    }
    require(active.size() == 219118, "depth 40 cross-check");
    return active;
}

struct Lookup {
    U64 period;
    std::vector<unsigned char> has_witness;
};

static Lookup make_lookup(unsigned prime, unsigned max_d) {
    const U64 full = ipow(prime, max_d);
    const U64 period = full - full/prime;
    Lookup table{period, std::vector<unsigned char>(period)};
    for (unsigned d = 2; d <= max_d; ++d) {
        const U64 modulus = ipow(prime, d);
        const auto tests = tests_at(prime, d, 4);
        U64 power = 1;
        for (U64 k = 0; k < period; ++k) {
            if (!table.has_witness[k])
                table.has_witness[k] = has_zero(power, modulus, tests);
            power = 2*power % modulus;
        }
        require(power == 1, "invalid lookup period");
    }
    return table;
}

// Check the longest low block of digits whose modulus fits in 64 bits.
static bool direct_witness(U128 k) {
    for (unsigned b = 3; b <= 50; ++b) {
        U64 modulus = 1;
        unsigned places = 0;
        while (modulus <= UINT64_MAX / b) {
            modulus *= b;
            ++places;
        }
        if (k <= 64) {
            const U128 number = (U128(1) << static_cast<unsigned>(k)) - 1;
            if (number <= b) continue;
            while (modulus > number) {
                modulus /= b;
                --places;
            }
        }
        U64 power = pow_mod(2, k, modulus);
        U64 tail = power ? power - 1 : modulus - 1;
        for (unsigned i = 0; i < places; ++i) {
            if (tail % b == 0) return true;
            tail /= b;
        }
    }
    std::cerr << "Unresolved exponent split at 10^12: "
              << static_cast<U64>(k / 1000000000000ULL) << ","
              << static_cast<U64>(k % 1000000000000ULL) << '\n';
    return false;
}

int main() {
    // All sieve positions exist: 2^(15*40)*3^40 < 2^1023, and the
    // lookup filters use at most 2^(4*8)*17^8 < 2^1023.
    for (unsigned k = 5; k < first_large; ++k)
        if (std::gcd(k, 6U) == 1) require(direct_witness(k), "small exponent");
    U64 period;
    const auto classes = ternary_sieve(period);
    std::vector<Lookup> tables;
    for (auto [q,d] : std::vector<std::pair<unsigned,unsigned>>{{5,8},{7,6},{11,5},{13,5},{17,4}})
        tables.push_back(make_lookup(q, d));
    std::vector<U64> steps;
    for (const auto& table : tables) steps.push_back(period % table.period);
    U64 visited = 0, direct = 0;
    for (auto entry : classes) {
        std::vector<U64> starts;
        for (const auto& table : tables) starts.push_back(entry.exponent % table.period);
        const U64 last = static_cast<U64>((exponent_limit - entry.exponent)/period);
        for (U64 j = entry.exponent < first_large ? 1 : 0; j <= last; ++j) {
            ++visited;
            bool found = false;
            for (unsigned i = 0; i < tables.size(); ++i) {
                const auto& tbl = tables[i];
                if (tbl.has_witness[(starts[i]+j*steps[i]) % tbl.period]) {
                    found = true;
                    break;
                }
            }
            if (!found) {
                ++direct;
                require(direct_witness(entry.exponent + U128(j)*period), "large exponent");
            }
        }
    }
    std::cout << "PASS k<=10^22, k>=5, gcd(k,6)=1. "
              << classes.size() << " classes modulo " << period << ", "
              << visited << " eligible exponents after lifting, "
              << direct << " direct tail checks.\n";
}
