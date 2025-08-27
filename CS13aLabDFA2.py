#Laboratory 1: Provide 3 examples of accepted and 3 rejected

#2.
# Accepted:		Rejected:
# 1. abbabb		1. abbaba
# 2. aabb		2. abbba
# 3. ababbbba	3. abab	

def automaton2(string):
    state = 'q0'
    for char in string:
        if state == 'q0':
            if char == 'a':
                state = 'q1'
            elif char == 'b':
                state = 'q2'
            else:
                return False
        elif state == 'q1':
            if char == 'a':
                state = 'q1'
            elif char == 'b':
                state = 'q3'
            else:
                return False
        elif state == 'q2':
            if char == 'a':
                state = 'q3'
            elif char == 'b':
                state = 'q2'
            else:
                return False
        elif state == 'q3':
            if char == 'a':
                state = 'q2'
            elif char == 'b':
                state = 'q1'
            else:
                return False

    return state in ['q1', 'q3']


if __name__ == "__main__":
    while True:
        user_input = input("\nEnter a string (a's and b's): ")
        if automaton2(user_input):
            print("ACCEPTED ✅")
        else:
            print("REJECTED ❌")

        choice = input("Do you want to try again? (y/n): ").lower()
        if choice != 'y':
            print("Exiting... Goodbye 👋")
            break
