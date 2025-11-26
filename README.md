# STU012

Capture The Flag Challenge - STU012

This repository contains my solution to the GrowthAxl book-review CTF challenge. The goal was to identify one manipulated book, locate a hidden injected review, and analyse genuine reviews in order to generate three flags.

FLAG1 - Summary

To begin, I generated my personal token by computing the SHA256 hash of the string "STU012" and taking the first eight characters in uppercase. Using this token, I filtered books.csv for entries with a perfect 5.0 rating and exactly 1234 reviews, which resulted in 150 suspicious books.

I then scanned all reviews for these books and found one containing my token. This pointed to the manipulated book with ASIN 0007177089. From its title, I extracted the first eight non-space characters and hashed that string to obtain FLAG1.

FLAG1 = 1a854604b6386e3a826750f5cadc9e78f35d9cf2c73fbe1e407062b496342350

FLAG2 - Summary

FLAG2 is linked to the injected review that contains my token E03F891A. The only review in the entire dataset containing this string is the fabricated one under the same ASIN. According to the challenge format, FLAG2 is simply the token wrapped appropriately.

FLAG2 = FLAG2{E03F891A}

FLAG3 - Summary

For FLAG3, I focused only on the reviews for ASIN 0007177089. The more detailed, descriptive reviews were treated as genuine. Across these reviews, three meaningful words appeared consistently and lowered the chance of a review being suspicious: information, reference, and read.

After concatenating these words with my numeric ID (“012”), I hashed the result using SHA256 and used the first 10 characters to form the final flag.

FLAG3 = FLAG3{5a845a037e}