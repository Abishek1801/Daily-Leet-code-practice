# Daily LeetCode Practice

My daily practice of LeetCode problems and pattern-printing exercises in Python.

📄 **[LeetCode_Practice.pdf](docs/LeetCode_Practice.pdf)** has every problem with its statement, my solution, a reference solution, and review comments on the approach and the code.

## Problems

### Arrays & Hashing
| Problem | LeetCode | Solution | Status |
|---|---|---|---|
| Two Sum | [1](https://leetcode.com/problems/two-sum/) | [two_sum.py](two_sum.py) | ✅ |
| Contains Duplicate | [217](https://leetcode.com/problems/contains-duplicate/) | [contains_duplicate.py](contains_duplicate.py) | ✅ |
| Valid Anagram | [242](https://leetcode.com/problems/valid-anagram/) | [Valid_Anagram.py](Valid_Anagram.py) | ⏳ |
| Set Mismatch | [645](https://leetcode.com/problems/set-mismatch/) | [Set_mismatch.py](Set_mismatch.py) | ⏳ |
| Find All Numbers Disappeared in an Array | [448](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) | [numbers_not_in_array.py](numbers_not_in_array.py) | ⏳ |
| How Many Numbers Are Smaller Than the Current Number | [1365](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/) | [smaller_number_in_array.py](smaller_number_in_array.py) | ⏳ |
| Max Consecutive Ones | [485](https://leetcode.com/problems/max-consecutive-ones/) | [maxconsecutiveones.py](maxconsecutiveones.py) | ✅ |
| Shuffle the Array | [1470](https://leetcode.com/problems/shuffle-the-array/) | [shuffle_array.py](shuffle_array.py) | ✅ |

### Two Pointers
| Problem | LeetCode | Solution | Status |
|---|---|---|---|
| Two Sum II - Input Array Is Sorted | [167](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | [twosum2.py](twosum2.py) | ✅ |
| Valid Palindrome | [125](https://leetcode.com/problems/valid-palindrome/) | [validpalindrome.py](validpalindrome.py) | ✅ |
| Valid Palindrome II | [680](https://leetcode.com/problems/valid-palindrome-ii/) | [validpalindrome2.py](validpalindrome2.py) | ✅ |

### Greedy
| Problem | LeetCode | Solution | Status |
|---|---|---|---|
| Best Time to Buy and Sell Stock | [121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | [besttimetobuyandsellstock.py](besttimetobuyandsellstock.py) | ✅ |

### Patterns
Star and number pattern exercises in [`Patterns/`](Patterns/): square, right-angled triangle, number pyramids, inverted pyramids, and star pyramid.

✅ solved · ⏳ to do

## Repo layout
```
.
├── *.py                 # LeetCode solutions
├── Patterns/            # pattern-printing exercises
└── docs/
    ├── LeetCode_Practice.pdf
    └── build_pdf.py     # regenerates the PDF
```

## Rebuilding the PDF
```bash
pip install reportlab
python3 docs/build_pdf.py
```
To add a problem, append an entry to `PROBLEMS` in `docs/build_pdf.py`. The "My Solution" section is read straight from the solution file.
