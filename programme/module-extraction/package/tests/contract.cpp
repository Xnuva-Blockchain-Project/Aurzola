// SPDX-License-Identifier: MIT
// Small integer contract only; native arith_uint256 tests remain mandatory.
#include <consensus/pow/retarget_arithmetic.h>
#include <bit>
#include <cassert>
#include <cstdint>

struct Target {
    std::uint64_t value;
    unsigned bits() const { return std::bit_width(value); }
    Target& operator>>=(unsigned s) { value >>= s; return *this; }
    Target& operator<<=(unsigned s) { value <<= s; return *this; }
    Target& operator*=(std::int64_t v) { value *= static_cast<std::uint64_t>(v); return *this; }
    Target& operator/=(std::int64_t v) { value /= static_cast<std::uint64_t>(v); return *this; }
    bool operator>(const Target& rhs) const { return value > rhs.value; }
};
int main()
{
    using xnuva::consensus_pow::ScaleLegacyTarget;
    assert(ScaleLegacyTarget(Target{101}, Target{1000}, 3, 2).value == 151);
    assert(ScaleLegacyTarget(Target{513}, Target{1000}, 3, 2).value == 768);
    assert(ScaleLegacyTarget(Target{513}, Target{1000}, 1, 3).value == 170);
    assert(ScaleLegacyTarget(Target{513}, Target{1000}, 4, 1).value == 1000);
    assert(ScaleLegacyTarget(Target{1025}, Target{2000}, 5, 4).value == 1280);
    assert(ScaleLegacyTarget(Target{1023}, Target{2000}, 5, 4).value == 1278);
}
