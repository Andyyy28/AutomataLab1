#Laboratory 1: Provide 3 examples of accepted and 3 rejected
#1.
# Accepted:		Rejected:
# 1.1010		1.1
# 2.001011		2.001
# 3.10101		3.0011

def automaton1(string):
    state = 'a'  # start state
    for char in string:
        if state == 'a':
            if char == '0':
                state = 'a'
            elif char == '1':
                state = 'b'
            else:
                return False  # invalid character
        elif state == 'b':
            if char == '0':
                state = 'c'
            elif char == '1':
                state = 'b'  # no transition, stay
            else:
                return False
        elif state == 'c':
            if char == '0':
                state = 'c'  # stays on 0
            elif char == '1':
                state = 'c'
            else:
                return False

    return state == 'c'


if __name__ == "__main__":
    while True:
        user_input = input("Enter a binary string (0s and 1s): ")
        if automaton1(user_input):
            print("ACCEPTED ✅")
        else:
            print("REJECTED ❌")

        choice = input("Do you want to try again? (y/n): ").lower()
        if choice != 'y':
            print("Exiting... Goodbye 👋")
            break
