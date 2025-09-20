# Lab 02 - Expressions, Conditionals, and Loops

In this lab, we'll learn how to use two of the most important features of a programming language:  conditionals and expressions.

## Getting Started

Be sure that you have accepted the assignment invitation within GitHub Classroom (by clicking on the link provided in the lab assignment on Canvas), before you proceed.  You want to clone your own copy of the repository (not the original, since you can't write to that repository).  The command to do so will look something like this:

```
git clone https://github.com/CSCI1030U/lab-02-rana-muniz
```

Be sure to change directory to a place where the rest of your CSCI1030U labs are stored, first, so that this command copies your lab assignment starter code into the proper place.

## Instructions

In this lab, you will edit the `lab02.py` file so that it meets the requirements described in the following sections.

### Part 1

The `lab02.py` file declares variables called `defense`, `attack`, and `hp`.  These variables have been set to some test values, for now, but you'll likely need to test various values to ensure that your code works correctly.

Write an `if` statement to check if `attack` is less than or equal to `defense`.  If `attack` is less than or equal to `defense`, then the attack will be unsuccessful and you will output `No damage, since the defense stat is too high.`.  If `attack` is greater than `defense`, you will calculate damage (using a new variable `damage`, set to `attack - defense`).  Subtract `damage` from the `hp` value of the enemy, and finally print the amount of damage and the resulting enemy HP.  Example output is given below:

```
3 damage inflicted, enemy HP is now 7.
```

Before you submit, set `defense` to `5`, `attack` to `8`, and `hp` to `10`.


### Part 2

At the end of the `lab02.py` file, write a small program that uses the following information:

 - Lab Mark:        (float, out of 10)
 - Midterm Mark:    (float, out of 80)
 - Final Exam Mark: (float, out of 180)

With these three values, compute the student's final mark, out of 100.  The lab mark must be scaled up to be out of 30 marks, the midterm mark must be scale down to be out of 30 marks, and the final exam must be scaled down to be out of 40 marks.  Finally, compute and output the student's letter grade according to the following ranges:

 -  0.0 (inclusive) to  50.0 (exclusive) - F
 - 50.0 (inclusive) to  60.0 (exclusive) - D
 - 60.0 (inclusive) to  70.0 (exclusive) - C
 - 70.0 (inclusive) to  80.0 (exclusive) - B
 - 80.0 (inclusive) to 100.0 (inclusive) - A

In the `lab02.py` file, the following values are already set:
```python
lab_mark = 9
midterm_mark = 40
final_exam_mark = 135
```

These values should produce the output given below:
```
This student's final grade is B.
```

Your code should work correctly for any other valid values for `lab_mark`, `midterm_mark`, and `final_exam_mark`.

### Part 3

Given in the `lab02.py` file are a list of words.  Use a loop to go through a long string, and count the number of vowels and the number of consonants (any other character, for simplicity).  You can assume that the string will contain strictly lowercase letters and spaces, so you will only need to look for lowercase vowels (`a`, `e`, `i`, `o`, or `u`).  Finally, output the ratio (rounded to two decimal places) of vowels to consonants (`vowel_count / consonant_count`) for the string.

Sample output for the string `the quick brown fox` has been given, below:

```
The vowel to consonant ratio of 'the quick brown fox' is 5 / 11 = 0.45.
```

## Verifying Correctness

Run the pre-written tests that verify that your lab assignment code passes, using the following command:

```
pytest
```

_Note: Be sure that you are in the correct directory, where your code (`lab02.py`) is located, or this command will not execute the tests._

Examine the output closely.  There should be hints about what went wrong, if any of the tests fail.  If you are struggling to figure it out, you can always ask for help (see __Getting Help__ for details).


## Getting Help

If your code does not work, there is always a lab instructor present during your lab period for assistance.  Them not having to mark lab assignment submissions means that they should have plenty of time to ensure that you are able to get your lab assignment submission working by the end of the lab period.

_**Note:** The lab instructor is likely to help you figure out what is wrong with your code, rather than tell you how to fix it directly.  The goal is for you to learn how to diagnose and fix your bugs on your own._



## How to Submit

First, ensure that your code passes the tests (see the section __Verifying Correctness__ for details).  If you are certain that your code passes all of the tests, then you can submit your work using the following commands:

```
git add --all
git commit -m "Lab 02 completed code"
git push origin main
```

Once you have submitted your work, you can also double check that your auto-grading was successful by clicking on the `Actions` tab in your repository page on GitHub.  Sometimes, this takes a few minutes to complete, so please be patient.
# Test commit - just checking Git