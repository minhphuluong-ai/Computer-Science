def main():
    # part 1

    defense = 5
    attack = 8
    hp = 10

    # TODO: YOUR CODE FOR PART 1 GOES HERE
    if attack <= defense:
        print("No damage, since the defense stat is too high")
    else:
        damage = attack - defense
        hp = hp - damage
    print(f"{damage} damage inficted, enemy HP is now {hp}.")
    # part 2

    lab_mark = 9
    midterm_mark = 40
    final_exam_mark = 135

    # TODO: YOUR CODE FOR PART 2 GOES HERE
    lab_scaled = (lab_mark/10)*30
    midterm_scaled = (midterm_mark/80)*30
    final_scaled = (final_exam_mark/180)*40
    final_grade = lab_scaled + midterm_scaled + final_scaled
    if final_grade < 50:
        letter = "F"
    elif final_grade < 60:
        letter = "D"
    elif final_grade < 70:
        letter = "C"
    elif final_grade < 80:
        letter = "B"
    elif final_grade < 100:
        letter = "A"
    print(f"This student's final grade is {letter}.")
    # part 3

    long_string = 'the quick brown fox'

    # TODO: YOUR CODE FOR PART 3 GOES HERE
    vowel = "aeiou"
    vowel_count = 0
    consonant_count = 0
    for char in long_string:
        if char in vowel:
            vowel_count += 1
        elif char != " ":
            consonant_count += 1
    ratio = vowel_count / consonant_count
    print(f"The vowel to consonant ratio of '{long_string}' is {vowel_count} / {consonant_count} = {ratio:.2f}.")

if __name__ == "__main__":
    main()