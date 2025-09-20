import lab02
import sys

# This function tests your lab 02 code, ensuring that it prints the correct output
def test_main(capsys):
    lab02.main() # run the student's code
    captured = capsys.readouterr()
    sys.stderr.write('actual output:\n')
    sys.stderr.write(captured.out + '\n')
    correct_output = "3 damage inflicted, enemy HP is now 7.\nThis student's final grade is B.\nThe vowel to consonant ratio of 'the quick brown fox' is 5 / 11 = 0.45.\n"

    sys.stderr.write('correct output:\n')
    sys.stderr.write(correct_output + '\n')
    assert captured.out == correct_output # verify that the output is a match
