# 90 Python practice programs

A collection of small command-line exercises, from comparing two numbers to processing strings and writing files. Pick a script and run it directly; there is no central menu or required execution order.

## First run

With Git and Python 3 installed:

```bash
git clone https://github.com/AnneMukeshBalaji/90_programs.git
cd 90_programs
python program01.py
```

Enter two integers when prompted. For example:

```text
Enter Number 1 : 7
Enter Number 2 : 12
Max Number is : 12
```

Use `python3` instead of `python` if that is how Python 3 is installed on your system.

## Pick a problem

| Script | What it does | Try this |
| --- | --- | --- |
| [01](program01.py) | Compares two integers | Enter equal numbers to check the tie case. |
| [12](program12.py) | Breaks an amount into notes and coins | Trace how integer division and the remainder work together. |
| [34](program34.py) | Spells a number digit by digit | Try a negative number with a zero in the middle. |
| [47](program47.py) | Checks whether a number equals the sum of its digits’ factorials | Compare `145` with `146`. |
| [65](program65.py) | Counts letters, digits and other characters | Include a space and punctuation. |
| [77](program77.py) | Writes multiple lines to a file | Enter `END` on its own line to finish. |
| [90](program90.py) | Swaps uppercase and lowercase letters | Try `Calibo` and compare with `cALIBO`. |

## Practice safely

Run file exercises in a scratch folder and use a new filename. In particular, `program77.py` opens its destination in write mode and will replace an existing file's contents.

For a quick check without interactive prompts, import a helper from the repository root:

```bash
python -c "from program90 import reverse_case; assert reverse_case('Calibo') == 'cALIBO'"
```

A passing assertion exits silently. Try extending the check with digits, punctuation or an empty string.
