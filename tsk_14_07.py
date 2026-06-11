import sys
from collections import deque

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    q1 = deque(int(x) for x in input_data[1:1 + (n // 2)])
    q2 = deque(int(x) for x in input_data[1 + (n // 2):])
    
    turns = 0
    max_turns = 2 * 10**5
    while q1 and q2 and turns < max_turns:
        card1 = q1.popleft()
        card2 = q2.popleft()
        if card1 == 0 and card2 == n - 1:
            winner = 1
        elif card2 == 0 and card1 == n - 1:
            winner = 2
        elif card1 > card2:
            winner = 1
        else:
            winner = 2
        if winner == 1:
            q1.append(card1)
            q1.append(card2)
        else:
            q2.append(card1)
            q2.append(card2)
            
        turns += 1
        
    if turns == max_turns:
        print("draw")
    elif not q1:
        print(f"second {turns}")
    elif not q2:
        print(f"first {turns}")

if __name__ == "__main__":
    main()
