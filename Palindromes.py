def isPalindrome(String):

left_pos=0
right pos=len(String)-1

while right_pos  >= left_pos:

if not string[left_pos]== string[right_pos]:
    return false
    left_pos += 1
    right pos -= 1
    return true

    print("Print is this a Palindrome?")
    print(isPalindrome("apple"))