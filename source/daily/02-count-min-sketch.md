# 2. Count-min sketch and top-K

![Count-min sketch diagram](visuals/count_min_sketch.svg)

Concept page: [Count-min sketch and top-K](https://ks2002119.github.io/interview-prep/system-design/pages/c23-count-min-sketch-and-top-k.html).

## Step 1. Recall (5 minutes, from memory, out loud)

From the Bloom filter lesson:

1. Bits per item for 1% and for 0.1%?
2. Which answer can a Bloom filter never get wrong, and why does that decide where you may use it?
3. Name two ways to handle deletion.

Check yourself against [lesson 1](01-bloom-filter.md).

## Step 2. Read (5 minutes)

Read the concept page.

## The one idea

A count-min sketch answers "how many times have I seen this?" in fixed memory. It can count too high. It never counts too low. The size of the error depends on the total number of events, not on the item. So it is good for the big items and useless for the small ones.

It is a Bloom filter that counts: several hash rows, counters instead of bits, and you take the smallest counter because it has the least pollution from other items.

## Step 3. Exercise (12 minutes, paper only, no AI)

Formulas from the concept page: width w = e / ε (e is 2.718), depth d = ln(1 / δ), 4-byte counters. Worst overcount = ε x N, where N is the total events.

1. Size a sketch for ε = 0.0005 and δ = 0.01. Give w, d and memory.
2. That sketch takes 2 billion events in a day. What is the worst overcount? Is the sketch useful for an advertiser with 50 million clicks? For one with 3,000 clicks?
3. Out loud, under 60 seconds: 50 partitions each keep a local top 10 advertisers by clicks and send it to an aggregator, which merges them into a global top 10. What goes wrong, and give two fixes.

## Answers (cover these until you are done)

1. w = 2.718 / 0.0005 = 5,437. d = ln(100) = 4.6, round up to 5. Memory = 5,437 x 5 x 4 bytes = about 109 KB.
2. Worst overcount = 0.0005 x 2 billion = 1 million.
   - 50 million clicks: off by at most 2%. Useful.
   - 3,000 clicks: could read as 1,003,000. Useless.
   - The point: say "this is for heavy hitters only" before the interviewer asks.
3. An advertiser that is 11th on every partition is in no local top 10, but its total can be the highest of all. The aggregator never sees it.
   - Fix A: partition the stream by advertiser ID. Then every click for one advertiser lands on one partition and local counts are complete.
   - Fix B: have each partition send its sketch as well. Sketches with the same size and hash functions add cell by cell. Take the union of all local candidates and look each one up in the merged sketch.
   - Weaker fix: send local top 100 instead of top 10. Lowers the risk, does not remove it.

## What a staff-level interviewer asks next

1. **"Clicks are billed. Can you bill from the sketch?"** No. It overcounts and you cannot say by how much for one item. The sketch drives the live dashboard. An exact batch job over the raw log produces the billing numbers.
2. **"Top K over the last hour, updated every minute?"** One sketch per minute. Keep the last 60 and add them. Drop the oldest each minute. You never subtract.
3. **"How do you cut the overcount without more memory?"** Conservative update: on each event, raise only the counters that equal the current minimum.
4. **"Why not keep K counters and skip the sketch?"** That is the Space-Saving algorithm. It gives fixed bounds and less memory when you only need top K. The sketch is better when you also need a count for any item on request.

## Recall questions

1. Which direction is a count-min sketch wrong in, and why do you take the minimum?
2. The error is a share of what number? What does that mean for rare items?
3. Why can a global top 10 built from local top 10s be wrong?
