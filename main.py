# SPDX-License-Identifier: MIT
import os

# Golden Foot Cream: scented foot class. One 50g jar bottle: 30g
# shea + 15g coconut + 3.5g beeswax + 1.5g fragrance (3%, 30 drops).
RECIPE = (
    "Golden Foot Cream, a J'adore-inspired scented foot cream for "
    "one 50g jar bottle: melt 30g shea butter, 15g coconut oil and "
    "3.5g beeswax in a jug over simmering water, take off the heat "
    "and stir in 1.5g fragrance oils (3%, 30 drops) base first: "
    "musk 3, vanilla 3, cedar 1, blackberry 1; then heart: jasmine "
    "3, lily-of-the-valley 1, tuberose 1, freesia 1, rose 3, orchid "
    "1, plum 1, violet 1; then top last: pear 3, melon 1, magnolia "
    "1, peach 1, mandarin 1, bergamot 1. Pour into the jar, set 2 "
    "hours. Rest cool and dark 7 days; sniff-test day 3, remelt "
    "with 1 drop jasmine if the heart feels shy. Massage a "
    "teaspoon into heels and soles before bed, pull on cotton "
    "socks, dab wrists too: pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar trails 6-8 hours. Patch test a dab on your "
    "inner forearm, wait 24 hours, skip broken skin, wash off if "
    "it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
