"""Build docs/LeetCode_Practice.pdf from the solution files in this repo.

"My solution" is read live from each file, so re-running this script always
reflects the current code. To add a problem, append an entry to PROBLEMS.

Usage:  pip install reportlab && python3 docs/build_pdf.py
"""
from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "LeetCode_Practice.pdf"

PROBLEMS = [
    # ------------------------------------------------------------ Arrays & Hashing
    {
        "section": "Arrays & Hashing",
        "title": "Two Sum",
        "source": "LeetCode 1 (Easy)",
        "file": "two_sum.py",
        "problem": "Given an array of integers <b>nums</b> and an integer <b>target</b>, return the indices "
                   "of the two numbers that add up to target. Exactly one solution exists and you may not "
                   "use the same element twice.<br/><br/>"
                   "<b>Example:</b> nums = [2,7,11,15], target = 9 &rarr; [0,1]",
        "reference": '''class Solution:
    def twoSum(self, nums, target):
        seen = {}                      # value -> index
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i''',
        "approach": "Correct, optimal one-pass hash map approach. For each number you check whether its "
                    "complement was already seen. Time O(n), space O(n). This is the standard answer.",
        "code": "Logic is right, but the loop variable names are swapped: <font face='Courier'>enumerate</font> "
                "yields (index, value), and you named them <font face='Courier'>x, i</font>, so <i>i</i> is the "
                "value and <i>x</i> is the index. That is the opposite of convention and makes the code hard "
                "to read. Rename to <font face='Courier'>for i, num in enumerate(nums)</font>. Returning a "
                "tuple is accepted by LeetCode, but a list matches the expected output. Fix the "
                "'initailize' typo in the comment.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "Contains Duplicate",
        "source": "LeetCode 217 (Easy)",
        "file": "contains_duplicate.py",
        "problem": "Given an integer array <b>nums</b>, return true if any value appears at least twice, "
                   "and false if every element is distinct.<br/><br/>"
                   "<b>Example:</b> nums = [1,2,3,1] &rarr; true",
        "reference": '''class Solution:
    def containsDuplicate(self, nums):
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False''',
        "approach": "Optimal. A set gives O(1) lookups, so the scan is O(n) time and O(n) space, and it "
                    "exits early as soon as a duplicate is found. The one-liner in your comment "
                    "(len(nums) != len(set(nums))) is shorter but always builds the full set.",
        "code": "Clean and readable. The method name <font face='Courier'>containsduplicate</font> should be "
                "<font face='Courier'>containsDuplicate</font> to match LeetCode's signature, otherwise it "
                "will not run there. The driver code at the bottom is fine locally; wrap it in "
                "<font face='Courier'>if __name__ == \"__main__\":</font> like your Pattern files.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "Valid Anagram",
        "source": "LeetCode 242 (Easy)",
        "file": "Valid_Anagram.py",
        "problem": "Given two strings <b>s</b> and <b>t</b>, return true if t is an anagram of s "
                   "(same letters with the same counts), and false otherwise.<br/><br/>"
                   "<b>Example:</b> s = \"anagram\", t = \"nagaram\" &rarr; true",
        "reference": '''class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            if count.get(ch, 0) == 0:
                return False
            count[ch] -= 1
        return True''',
        "approach": "Not attempted yet. The file is empty. Idea: count characters of s with a hash map, "
                    "then decrement with t. O(n) time, O(1) space (at most 26 letters). "
                    "Alternative: sorted(s) == sorted(t), O(n log n).",
        "code": "No code yet.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "Set Mismatch",
        "source": "LeetCode 645 (Easy)",
        "file": "Set_mismatch.py",
        "problem": "A set originally contained 1..n, but one number was duplicated, replacing another. "
                   "Return [duplicate, missing].<br/><br/>"
                   "<b>Example:</b> nums = [1,2,2,4] &rarr; [2,3]",
        "reference": '''class Solution:
    def findErrorNums(self, nums):
        n = len(nums)
        seen = set()
        dup = -1
        for num in nums:
            if num in seen:
                dup = num
            seen.add(num)
        missing = n * (n + 1) // 2 - sum(seen)
        return [dup, missing]''',
        "approach": "Not attempted yet. The file is empty. Idea: a set finds the duplicate; the missing "
                    "number is the expected sum 1..n minus the sum of distinct values. O(n) time, O(n) space.",
        "code": "No code yet.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "Find All Numbers Disappeared in an Array",
        "source": "LeetCode 448 (Easy)",
        "file": "numbers_not_in_array.py",
        "problem": "Given an array <b>nums</b> of n integers where each nums[i] is in [1, n], return all "
                   "integers in [1, n] that do not appear in nums.<br/><br/>"
                   "<b>Example:</b> nums = [4,3,2,7,8,2,3,1] &rarr; [5,6]",
        "reference": '''class Solution:
    def findDisappearedNumbers(self, nums):
        present = set(nums)
        return [i for i in range(1, len(nums) + 1)
                if i not in present]''',
        "approach": "Not attempted yet. The file is empty. Idea: put nums in a set and check 1..n. "
                    "O(n) time, O(n) space. Follow-up (O(1) extra space): mark index abs(x)-1 as negative, "
                    "then positives' indices + 1 are missing.",
        "code": "No code yet.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "How Many Numbers Are Smaller Than the Current Number",
        "source": "LeetCode 1365 (Easy)",
        "file": "smaller_number_in_array.py",
        "problem": "For each nums[i], count how many numbers in the array are strictly smaller than it, "
                   "and return the counts.<br/><br/>"
                   "<b>Example:</b> nums = [8,1,2,2,3] &rarr; [4,0,1,1,3]",
        "reference": '''class Solution:
    def smallerNumbersThanCurrent(self, nums):
        first_index = {}
        for i, num in enumerate(sorted(nums)):
            if num not in first_index:
                first_index[num] = i
        return [first_index[num] for num in nums]''',
        "approach": "Not attempted yet. The file is empty. Idea: after sorting, the first position of a "
                    "value equals how many numbers are smaller. O(n log n). Brute force with two loops is "
                    "O(n^2) and also passes.",
        "code": "No code yet.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "Max Consecutive Ones",
        "source": "LeetCode 485 (Easy)",
        "file": "maxconsecutiveones.py",
        "problem": "Given a binary array <b>nums</b>, return the maximum number of consecutive 1's.<br/><br/>"
                   "<b>Example:</b> nums = [1,1,0,1,1,1] &rarr; 3",
        "reference": '''class Solution:
    def findMaxConsecutiveOnes(self, nums):
        count = best = 0
        for num in nums:
            if num == 1:
                count += 1
                best = max(best, count)
            else:
                count = 0
        return best''',
        "approach": "Correct idea: keep a running streak and reset on 0. Time O(n). However you store every "
                    "streak value in a list, which costs O(n) extra space when O(1) is enough.",
        "code": "Replace the <font face='Courier'>arr</font> list with a single <font face='Courier'>best</font> "
                "variable updated in the loop. <font face='Courier'>max(arr)</font> would also crash on an "
                "empty list. Iterate directly (<font face='Courier'>for num in nums</font>) instead of "
                "<font face='Courier'>range(len(nums))</font>. Nice that the problem statement is in the "
                "file as comments.",
    },
    {
        "section": "Arrays & Hashing",
        "title": "Shuffle the Array",
        "source": "LeetCode 1470 (Easy)",
        "file": "shuffle_array.py",
        "problem": "Given nums of 2n elements [x1..xn, y1..yn], return [x1,y1,x2,y2,...,xn,yn].<br/><br/>"
                   "<b>Example:</b> nums = [2,5,1,3,4,7], n = 3 &rarr; [2,3,5,4,1,7]",
        "reference": '''class Solution:
    def shuffle(self, nums, n):
        result = []
        for i in range(n):
            result.append(nums[i])
            result.append(nums[n + i])
        return result''',
        "approach": "Optimal. Index i pairs with index n + i. O(n) time, O(n) space for the output.",
        "code": "Clean, correct, and identical to the standard solution. Good variable naming and the "
                "problem statement is documented at the top.",
    },
    # ------------------------------------------------------------ Two Pointers
    {
        "section": "Two Pointers",
        "title": "Two Sum II - Input Array Is Sorted",
        "source": "LeetCode 167 (Medium)",
        "file": "twosum2.py",
        "problem": "Given a 1-indexed array <b>numbers</b> sorted in non-decreasing order, return the "
                   "1-based indices of two numbers adding up to <b>target</b>, using O(1) extra space.<br/><br/>"
                   "<b>Example:</b> numbers = [2,7,11,15], target = 9 &rarr; [1,2]",
        "reference": '''class Solution:
    def twoSum(self, numbers, target):
        left, right = 0, len(numbers) - 1
        while left < right:
            s = numbers[left] + numbers[right]
            if s == target:
                return [left + 1, right + 1]
            if s > target:
                right -= 1
            else:
                left += 1''',
        "approach": "Optimal. Because the array is sorted, a too-large sum means move right inward, "
                    "too-small means move left inward. O(n) time, O(1) space.",
        "code": "Correct and clean. Minor style: add a space in <font face='Courier'>return [left+1, right+1]</font>. "
                "Initialising left before right reads more naturally.",
    },
    {
        "section": "Two Pointers",
        "title": "Valid Palindrome",
        "source": "LeetCode 125 (Easy)",
        "file": "validpalindrome.py",
        "problem": "A phrase is a palindrome if, after lowercasing and removing non-alphanumeric "
                   "characters, it reads the same forward and backward. Return true if <b>s</b> is one.<br/><br/>"
                   "<b>Example:</b> \"A man, a plan, a canal: Panama\" &rarr; true",
        "reference": '''class Solution:
    def isPalindrome(self, s):
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True''',
        "approach": "Optimal. Two pointers skip non-alphanumeric characters in place, so no cleaned copy "
                    "of the string is built. O(n) time, O(1) space.",
        "code": "Excellent. The inner loops correctly keep the left &lt; right guard, and the comments are "
                "clear. No changes needed.",
    },
    {
        "section": "Two Pointers",
        "title": "Valid Palindrome II",
        "source": "LeetCode 680 (Easy)",
        "file": "validpalindrome2.py",
        "problem": "Given a string <b>s</b>, return true if it can be a palindrome after deleting "
                   "<b>at most one</b> character.<br/><br/>"
                   "<b>Example:</b> s = \"abca\" &rarr; true (delete 'c')",
        "reference": '''class Solution:
    def validPalindrome(self, s):
        def is_pal(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l, r = l + 1, r - 1
            return True

        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return is_pal(l + 1, r) or is_pal(l, r - 1)
            l, r = l + 1, r - 1
        return True''',
        "approach": "Optimal. On the first mismatch, try skipping either the left or the right character "
                    "and check the rest. O(n) time, O(1) space.",
        "code": "Clean and well structured. The helper as a nested function is a good choice. "
                "No changes needed.",
    },
    # ------------------------------------------------------------ Greedy
    {
        "section": "Greedy / Sliding Window",
        "title": "Best Time to Buy and Sell Stock",
        "source": "LeetCode 121 (Easy)",
        "file": "besttimetobuyandsellstock.py",
        "problem": "Given <b>prices</b> where prices[i] is the price on day i, choose one day to buy and a "
                   "later day to sell to maximise profit. Return the max profit, or 0.<br/><br/>"
                   "<b>Example:</b> prices = [7,1,5,3,6,4] &rarr; 5",
        "reference": '''class Solution:
    def maxProfit(self, prices):
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        return max_profit''',
        "approach": "Optimal. Track the lowest price so far and the best profit selling today. "
                    "O(n) time, O(1) space.",
        "code": "Correct and readable. <font face='Courier'>prices[0]</font> would fail on an empty list "
                "(LeetCode guarantees at least one price, so it is fine there); "
                "<font face='Courier'>float(\"inf\")</font> avoids that.",
    },
    # ------------------------------------------------------------ Patterns
    {
        "section": "Patterns",
        "title": "Square Pattern",
        "source": "Pattern 1",
        "file": "Patterns/printsquare.py",
        "problem": "Print an N x N square of stars.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>* * *<br/>* * *<br/>* * *</font>",
        "reference": '''def pattern1(N):
    for i in range(N):
        print("* " * N)''',
        "approach": "Correct. Nested loops: outer for rows, inner for columns. O(N^2).",
        "code": "Well commented. Driver code should go under <font face='Courier'>if __name__ == \"__main__\":</font> "
                "for consistency with your other pattern files.",
    },
    {
        "section": "Patterns",
        "title": "Right-Angled Triangle (stars)",
        "source": "Pattern 2",
        "file": "Patterns/Right-Angled Triangle Pattern.py",
        "problem": "Print a right-angled triangle where row i has i stars.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>*<br/>* *<br/>* * *</font>",
        "reference": '''def pattern2(N):
    for i in range(1, N + 1):
        print("* " * i)''',
        "approach": "Correct. Uses string repetition instead of an inner loop, which is concise.",
        "code": "Clean. No changes needed.",
    },
    {
        "section": "Patterns",
        "title": "Right-Angled Number Pyramid",
        "source": "Pattern 3",
        "file": "right_angle_triangle.py",
        "problem": "Row i prints the numbers 1..i.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>1<br/>1 2<br/>1 2 3</font>",
        "reference": '''def pattern3(N):
    for i in range(1, N + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()''',
        "approach": "Correct.",
        "code": "The method is named <font face='Courier'>printstars</font> but prints numbers. Rename it. "
                "This file is the same as <i>Patterns/Right-Angled Number Pyramid - II.py</i>; consider "
                "keeping just one copy in Patterns/.",
    },
    {
        "section": "Patterns",
        "title": "Right-Angled Number Pyramid - II",
        "source": "Pattern 3",
        "file": "Patterns/Right-Angled Number Pyramid - II.py",
        "problem": "Row i prints the numbers 1..i.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>1<br/>1 2<br/>1 2 3</font>",
        "reference": '''def pattern3(N):
    for i in range(1, N + 1):
        print(*range(1, i + 1))''',
        "approach": "Correct. O(N^2).",
        "code": "Clean, uses the <font face='Courier'>__main__</font> guard. No changes needed.",
    },
    {
        "section": "Patterns",
        "title": "Right-Angled Number Pyramid - III",
        "source": "Pattern 4",
        "file": "Patterns/Right-Angled Number Pyramid - III.py",
        "problem": "Row i prints the number i, i times.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>1<br/>2 2<br/>3 3 3</font>",
        "reference": '''def pattern4(N):
    for i in range(1, N + 1):
        print((str(i) + " ") * i)''',
        "approach": "Correct. Only difference from II is printing i instead of j.",
        "code": "Clean. (The file was missing its .py extension; that has been fixed.)",
    },
    {
        "section": "Patterns",
        "title": "Inverted Right Pyramid (stars)",
        "source": "Pattern 5",
        "file": "Patterns/Inverted Right Pyramid.py",
        "problem": "Row i (from 0) prints N - i stars.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>* * *<br/>* *<br/>*</font>",
        "reference": '''def pattern5(N):
    for i in range(N):
        print("* " * (N - i))''',
        "approach": "Correct. range(N, i, -1) produces N - i iterations.",
        "code": "Works, though <font face='Courier'>range(N - i)</font> expresses the same count more directly.",
    },
    {
        "section": "Patterns",
        "title": "Inverted Numbered Right Pyramid",
        "source": "Pattern 6",
        "file": "Patterns/Inverted Numbered Right Pyramid.py",
        "problem": "Row i (from 0) prints 1..N-i.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>1 2 3<br/>1 2<br/>1</font>",
        "reference": '''def pattern6(N):
    for i in range(N):
        for j in range(1, N - i + 1):
            print(j, end=" ")
        print()''',
        "approach": "Correct.",
        "code": "<font face='Courier'>N-j+1</font> with a descending j is a roundabout way to count up. "
                "Looping <font face='Courier'>j in range(1, N - i + 1)</font> and printing j is easier to read.",
    },
    {
        "section": "Patterns",
        "title": "Star Pyramid",
        "source": "Pattern 7",
        "file": "Patterns/Star pyramid.py",
        "problem": "Print a centred pyramid; row i has 2i+1 stars.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>&nbsp;&nbsp;*<br/>&nbsp;***<br/>*****</font>",
        "reference": '''def pattern7(N):
    for i in range(N):
        spaces = " " * (N - i - 1)
        print(spaces + "*" * (2 * i + 1) + spaces)''',
        "approach": "Correct. Leading spaces N-i-1, stars 2i+1.",
        "code": "Good comments. The trailing-spaces loop is harmless but invisible in output; "
                "string multiplication would shorten all three loops.",
    },
    {
        "section": "Patterns",
        "title": "Inverted Star Pyramid",
        "source": "Pattern 8",
        "file": "Patterns/Inverted star pyramid.py",
        "problem": "Print the Star Pyramid upside down; row i has 2(N-i)-1 stars.<br/><br/><b>N = 3:</b><br/>"
                   "<font face='Courier'>*****<br/>&nbsp;***<br/>&nbsp;&nbsp;*</font>",
        "reference": '''def pattern8(N):
    for i in range(N):
        spaces = " " * i
        print(spaces + "*" * (2 * (N - i) - 1) + spaces)''',
        "approach": "Not attempted yet. The file is empty. Idea: same as Star Pyramid but spaces grow "
                    "with i and stars shrink.",
        "code": "No code yet.",
    },
]


def build():
    ss = getSampleStyleSheet()
    h_title = ParagraphStyle("t", parent=ss["Title"], fontSize=26, spaceAfter=6)
    sub = ParagraphStyle("s", parent=ss["Normal"], alignment=TA_CENTER, textColor=colors.grey)
    h_sec = ParagraphStyle("sec", parent=ss["Heading1"], textColor=colors.HexColor("#1f4e79"))
    h_q = ParagraphStyle("q", parent=ss["Heading2"], spaceBefore=4, textColor=colors.HexColor("#222222"))
    label = ParagraphStyle("l", parent=ss["Heading4"], spaceBefore=8, spaceAfter=3,
                           textColor=colors.HexColor("#1f4e79"))
    body = ParagraphStyle("b", parent=ss["BodyText"], leading=14)
    meta = ParagraphStyle("m", parent=body, textColor=colors.grey, fontSize=9)
    code = ParagraphStyle("c", fontName="Courier", fontSize=8.5, leading=11)

    def code_box(text, bg):
        t = Table([[Preformatted(text.rstrip() or "# (empty file)", code)]], colWidths=[170 * mm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
            ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        return t

    story = [Spacer(1, 60 * mm), Paragraph("Daily LeetCode Practice", h_title),
             Paragraph(f"{len(PROBLEMS)} problems &middot; updated {date.today():%B %d, %Y}", sub),
             Spacer(1, 12 * mm)]

    rows = [["#", "Problem", "Source", "Status"]]
    for n, p in enumerate(PROBLEMS, 1):
        done = (ROOT / p["file"]).read_text().strip() != ""
        rows.append([str(n), p["title"], p["source"], "Solved" if done else "To do"])
    toc = Table(rows, colWidths=[10 * mm, 90 * mm, 45 * mm, 20 * mm])
    toc.setStyle(TableStyle([
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e79")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f6fa")]),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cccccc")),
    ]))
    story += [PageBreak(), Paragraph("Contents", h_sec), toc]

    section = None
    for n, p in enumerate(PROBLEMS, 1):
        story.append(PageBreak())
        if p["section"] != section:
            section = p["section"]
            story.append(Paragraph(section, h_sec))
        mine = (ROOT / p["file"]).read_text()
        story += [
            Paragraph(f"{n}. {p['title']}", h_q),
            Paragraph(f"{p['source']} &middot; file: {p['file']}", meta),
            Paragraph("Problem", label), Paragraph(p["problem"], body),
            KeepTogether([Paragraph("My Solution", label), code_box(mine, "#fbfbf5")]),
            KeepTogether([Paragraph("Reference Solution", label), code_box(p["reference"], "#f2f8f2")]),
            Paragraph("Comment on the Approach", label), Paragraph(p["approach"], body),
            Paragraph("Comment on the Code", label), Paragraph(p["code"], body),
        ]

    def footer(canvas, doc):
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)
        canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"Page {doc.page}")

    SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                      topMargin=18 * mm, bottomMargin=18 * mm,
                      title="Daily LeetCode Practice").build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
