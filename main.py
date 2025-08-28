import sys
sys.dont_write_bytecode = True

from dictionary.translation import eng_to_bodo

nameInp = input("Enter name to translate:  ")
print(eng_to_bodo(nameInp))