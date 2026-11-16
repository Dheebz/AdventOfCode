"""Not Enough Minerals -- Advent of Code 2022 Day 19."""

from __future__ import annotations

from functools import cache

from src.solution import Solution

Blueprint = dict[str, tuple[int, int, int]]  # ore, clay, obsidian cost


def max_geodes(bp: Blueprint, time_limit: int) -> int:
    """Search for the most geodes collectible within the time limit.

    If a geode robot is affordable, this solver considers only that build.
    This input-specific pruning rule is not proven for arbitrary blueprints.
    """
    max_ore_cost = max(cost[0] for cost in bp.values())
    max_clay_cost = bp["obsidian"][1]
    max_obs_cost = bp["geode"][2]

    best_so_far = [0]

    @cache
    def dfs(
        time_left: int,
        ore: int,
        clay: int,
        obs: int,
        geodes: int,
        ore_r: int,
        clay_r: int,
        obs_r: int,
        geo_r: int,
    ) -> int:
        if time_left == 0:
            return geodes

        # Optimistically add a geode robot every remaining minute. Even this
        # cannot beat the best result, so no completion of this branch can.
        max_possible = geodes + geo_r * time_left + (time_left * (time_left - 1)) // 2
        if max_possible <= best_so_far[0]:
            return geodes

        # Future spending is capped by the most any one robot can cost per
        # minute, less what existing robots will produce in the remaining time.
        ore = min(ore, time_left * max_ore_cost - ore_r * (time_left - 1))
        clay = min(clay, time_left * max_clay_cost - clay_r * (time_left - 1))
        obs = min(obs, time_left * max_obs_cost - obs_r * (time_left - 1))

        best = geodes  # assume we build nothing else
        # Decide what to build this minute
        build_options = []
        # Prefer an immediately affordable geode robot and prune alternatives;
        # this is a heuristic assumption rather than general dominance proof.
        if ore >= bp["geode"][0] and obs >= bp["geode"][2]:
            build_options = ["geode"]
        else:
            if ore_r < max_ore_cost and ore >= bp["ore"][0]:
                build_options.append("ore")
            if clay_r < max_clay_cost and ore >= bp["clay"][0]:
                build_options.append("clay")
            if (
                obs_r < max_obs_cost
                and ore >= bp["obsidian"][0]
                and clay >= bp["obsidian"][1]
            ):
                build_options.append("obsidian")
            build_options.append(None)

        for choice in build_options:
            n_ore, n_clay, n_obs, n_geo = ore, clay, obs, geodes
            n_ore_r, n_clay_r, n_obs_r, n_geo_r = ore_r, clay_r, obs_r, geo_r
            if choice:
                cost = bp[choice]
                n_ore -= cost[0]
                n_clay -= cost[1]
                n_obs -= cost[2]
            # collect resources
            n_ore += ore_r
            n_clay += clay_r
            n_obs += obs_r
            n_geo += geo_r

            if choice == "ore":
                n_ore_r += 1
            elif choice == "clay":
                n_clay_r += 1
            elif choice == "obsidian":
                n_obs_r += 1
            elif choice == "geode":
                n_geo_r += 1

            best = max(
                best,
                dfs(
                    time_left - 1,
                    n_ore,
                    n_clay,
                    n_obs,
                    n_geo,
                    n_ore_r,
                    n_clay_r,
                    n_obs_r,
                    n_geo_r,
                ),
            )

        best_so_far[0] = max(best_so_far[0], best)
        return best

    return dfs(time_limit, 0, 0, 0, 0, 1, 0, 0, 0)


type Data = list[Blueprint]


class Puzzle(Solution[Data]):
    def parse(self, text: str) -> list[Blueprint]:
        """Parse blueprint costs."""
        blueprints: list[Blueprint] = []
        for line in text.strip().splitlines():
            parts = line.replace(":", "").replace(",", "").split()
            ore_robot = (int(parts[6]), 0, 0)
            clay_robot = (int(parts[12]), 0, 0)
            obs_robot = (int(parts[18]), int(parts[21]), 0)
            geo_robot = (int(parts[27]), 0, int(parts[30]))
            blueprints.append(
                {
                    "ore": ore_robot,
                    "clay": clay_robot,
                    "obsidian": obs_robot,
                    "geode": geo_robot,
                }
            )
        return blueprints

    def part1(self, blueprints: list[Blueprint]) -> int:
        """Quality level sum for 24 minutes."""
        total = 0
        for idx, bp in enumerate(blueprints, start=1):
            total += idx * max_geodes(bp, 24)
        return total

    def part2(self, blueprints: list[Blueprint]) -> int:
        """Product of max geodes for first three blueprints in 32 minutes."""
        product = 1
        for bp in blueprints[:3]:
            product *= max_geodes(bp, 32)
        return product


solution = Puzzle(year=2022, day=19, title="Not Enough Minerals")
