import re
history_file = 'history.txt'

def show_history():
   with open(history_file, 'r')as f:
    lines = f.readlines()
    if len(lines) == 0:
      print("No history found!")
    else:
      for line in reversed(lines):
        print(line.strip())
    

def clear_history():
  with open('history.txt', 'w')as f:
    f.write("")
    print("History Cleared")


def save_to_history(exp, result):
  with open('history.txt', 'a')as f:
    f.write(f"{exp} = {str(result)}\n")


def calculator(user_input):
    try: 
        if not re.fullmatch(r"[0-9+\-*/%().\s]+", user_input):
            print("Invalid forating : try like this (e.g 1 + 1 or 1 * 1)")
            return
        
        result = eval(user_input, {"__builtins__": None}, {})

        if isinstance(result, float) and result.is_integer():
            result = int(result)
        
        print(f"Result = {result}")
        save_to_history(user_input, result)
    except Exception as e:
       print(f"Error: {e}")
   


def main():
    print("====== SIMPLE CALCULATOR WITH | history | clear | exit | ======")
    while True:
        user_input = input("\nEnter Calculation(+,-,*,/,**,%) or command (history, clear, exit): ").strip()
        
        lower_input = user_input.lower()
        if lower_input == 'exit':
            print("Goodbye")
            break
        
        elif lower_input == 'clear':
          clear_history()
          continue      # skip asking for next calculation
        
        elif lower_input == 'history':
          show_history()
          continue  # skip asking for next calculation

        else:
         calculator(user_input)
    
        regenerate = input("Perform Next Calculation (Y/N): ").strip().upper()
     
        if regenerate != 'Y':
            print("\nThank you for using, have a good day")
            break
        

main()

    
