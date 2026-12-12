"""Exact finite checks of the periodic-block construction."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations


def accumulate(vector, index, value):
    vector[index] += value
    if not vector[index]:
        del vector[index]


def apply(columns, vector):
    result = defaultdict(Q)
    for index, coefficient in vector.items():
        for target, weight in columns[index].items():
            accumulate(result, target, coefficient * weight)
    return dict(result)


def norm(vector):
    return sum(map(abs, vector.values()))


def block(columns, target, earlier_period, period, start, length, b, n):
    offset = len(columns)
    ramp_length = b + n
    assert period % earlier_period == length % earlier_period == 0
    assert start - 1 - ramp_length >= 0
    assert length - 1 - ramp_length >= 0
    assert start + length < period
    small = Q(1, 2**n)
    scales = [small] * period
    pulse = [int(start <= i < start + length) for i in range(period)]
    for end in (start - 1, start + length - 1):
        for step in range(ramp_length + 1):
            scales[end - ramp_length + step] = small * 2**step
    orbit = [{target: Q(1)}]
    for step in range(1, earlier_period):
        orbit.append(apply(columns, orbit[-1]))
    assert apply(columns, orbit[-1]) == orbit[0]

    for phase in range(period):
        following = (phase + 1) % period
        entry = {offset + following: scales[following] / scales[phase]}
        jump = pulse[following] - pulse[phase]
        if jump:
            assert scales[phase] == 2**b
            entry[target] = jump / scales[phase]
        assert norm(entry) <= 3
        columns.append(entry)
    return offset, scales, pulse, orbit


def check_orbits(columns, data, start, length):
    offset, scales, pulse, orbit = data
    period = len(scales)
    comparisons = 0
    for phase in range(period):
        vector = {offset + phase: scales[phase]}
        contribution_count = 0
        for time in range(2 * period + 1):
            following = (phase + time) % period
            expected = {offset + following: scales[following]}
            jump = pulse[following] - pulse[phase]
            if jump:
                old_vector = orbit[(phase + time - start) % len(orbit)]
                expected.update({key: jump * val for key, val in old_vector.items()})
            assert vector == expected, (phase, time)
            if time < period:
                contribution_count += pulse[following]
            vector = apply(columns, vector)
            comparisons += 1
        assert contribution_count == length
    return comparisons


def check_stage_one():
    columns = [{0: Q(1)}]
    b, n, period = 8, 1, 88
    start, length = period // 2, period // 4
    data = block(columns, 0, 1, period, start, length, b, n)
    comparisons = check_orbits(columns, data, start, length)
    offset, scales, pulse, _ = data
    for time in range(period // 8 + 1):
        assert pulse[time] == 0 and pulse[start + time] == 1
        assert scales[time] == scales[start + time] == Q(1, 2)
    print(f"First long block, period={period}, phases by times={comparisons}")


def check_short_block_and_later_tail():
    columns = [{1: Q(2)}, {0: Q(1, 2)}]
    start, length, period = 11, 6, 20
    data = block(columns, 0, 2, period, start, length, 2, 1)
    comparisons = check_orbits(columns, data, start, length)
    offset, scales, pulse, _ = data
    for time in range(4, start):
        phase = start - time
        assert scales[phase] == scales[start] == Q(1, 2) and pulse[phase] == 0
        vector = {offset + phase: scales[phase]}
        for step in range(time):
            vector = apply(columns, vector)
        assert vector == {0: Q(1), offset + start: Q(1, 2)}

    cut = len(columns)
    horizon = 5
    b = 4 * (horizon + 1)
    data = block(columns, offset + start - 1, period, 100, 27, 40, b, 2)
    comparisons += check_orbits(columns, data, 27, 40)
    max_tail_gain = Q(0)
    for i in range(cut, len(columns)):
        vector = {i: Q(1)}
        for time in range(horizon + 1):
            old_norm = sum(abs(value) for key, value in vector.items() if key < cut)
            bound = time * 3**(time - 1) * Q(1, 2**b) if time else 0
            assert old_norm <= bound <= 1
            max_tail_gain = max(max_tail_gain, old_norm)
            vector = apply(columns, vector)
    assert max_tail_gain > 0
    print(f"Short and later blocks, periods=20,100, phases by times={comparisons}")
    print(f"Tail horizon={horizon}, maximum observed transfer={max_tail_gain}")


def check_residue_prefixes():
    total = 0
    for period in (1, 2, 3, 4):
        residue_sets = [
            set(residues)
            for size in range((period + 1) // 2, period + 1)
            for residues in combinations(range(period), size)
        ]
        start = 2 * period
        covered = start
        minimum = Q(1)
        for j, residues in enumerate(residue_sets):
            left, right = start * 2**j, start * 2**(j + 1)
            assert left % period == right % period == 0
            for time in range(left, right):
                covered += time % period in residues
                prefix = time + 1
                assert 4 * covered >= prefix
                minimum = min(minimum, Q(covered, prefix))
                total += 1
            assert 2 * covered >= right
        print(f"Residues J={period}, subsets={len(residue_sets)}, minimum prefix={minimum}")
    print(f"Residue prefixes tested={total}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", default="none", choices=["none"])
    args = parser.parse_args()
    print(f"Seed: {args.seed} (exhaustive exact arithmetic, no random sampling)")
    check_stage_one()
    check_short_block_and_later_tail()
    check_residue_prefixes()


if __name__ == "__main__":
    main()
