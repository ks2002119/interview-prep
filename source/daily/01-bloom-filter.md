# 1. Bloom filter

![Bloom filter diagram](visuals/bloom_filter.svg)

Concept page: [Bloom filter](https://ks2002119.github.io/interview-prep/system-design/pages/c22-bloom-filter.html). Read it first (5 minutes).

## The one idea

A Bloom filter answers "have I seen this?" in a fixed, small amount of memory. It can say "definitely no" or "probably yes". It never says "no" for something it has seen.

So the question that decides whether it fits is: **what does a wrong "yes" cost?**

## Exercise (12 minutes, paper only, no AI)

Use the rule from the concept page: about 9.6 bits per item at 1%, about 14.4 bits per item at 0.1%.

1. You have 500 million user IDs and want a 0.1% wrong-yes rate. How much memory, and how many hash functions?
2. You sized a filter for 1 billion items at 1% (7 hash functions). Traffic doubles and 2 billion items go in. Roughly what is the wrong-yes rate now? Use p = (1 - e^(-kn/m))^k.
3. An interviewer says: "Use a Bloom filter to drop duplicate ad clicks before billing." Say out loud, in under 60 seconds, why that is wrong as stated and how you would fix it.

## Answers (cover these until you are done)

1. 14.4 bits x 500 million = 7.2 billion bits = about 0.9 GB. 10 hash functions.
2. About 16%. Working: bits per item fell from 9.6 to 4.8, so kn/m = 7 / 4.8 = 1.46. e^(-1.46) = 0.23. (1 - 0.23)^7 = 0.77^7 = about 0.16. The point: a filter that overfills does not fail loudly. It quietly gets 16 times worse.
3. A wrong "yes" means a real click is treated as a duplicate and never billed. That is lost revenue, and you cannot see it happen. Fix: use the filter only as a first check. "Definitely no" means it is new, so skip the lookup and record it. "Probably yes" means go check the exact store (a keyed table of click IDs inside the dedupe window). The filter saves most lookups and the exact store makes the final call.

## What a staff-level interviewer asks next

1. **"How do you delete?"** You cannot clear a bit, because other items share it. Options: counting Bloom filter (counters, about 4 times the memory), cuckoo filter, or the one most real systems use: one filter per time window, and drop the whole filter when the window ends.
2. **"It is full. Now what?"** You cannot resize in place. Build a bigger one from the source data, or chain a new filter and check both (scalable Bloom filter).
3. **"Where does it live?"** In memory on each node is simplest. If shared across nodes, a node that restarts has an empty filter and answers "definitely no" for things it has seen. That breaks the no-wrong-no promise, so say how you rebuild it.
4. **"Why not just a hash set?"** 1 billion URLs in a set is about 100 GB. The filter is 1.2 GB. If the set fits in memory, use the set. It is exact and simpler.

## Recall questions

Answer these from memory the next day, before the next lesson.

1. Bits per item for 1% and for 0.1%?
2. Which answer can a Bloom filter never get wrong, and why does that decide where you may use it?
3. Name two ways to handle deletion.
