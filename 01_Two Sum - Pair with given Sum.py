# Given an array arr[] of n integers and a target value, check if there exists a pair whose sum equals the target. This is a variation of the 2-Sum problem.

# Examples:

# Input: arr[] = [0, -1, 2, -3, 1], target = -2
# Output: true
# Explanation: There is a pair (1, -3) with the sum equal to given target, 1 + (-3) = -2.

# Input: arr[] = [1, -2, 1, 0, 5], target = 0
# Output: false
# Explanation: There is no pair with sum equals to given target.

def main(arr, target):

    for i in range(0, len(arr)):

        num = arr[i]    #

        for j in range(i+1, len(arr)):

            num_2 = arr[j]

            if num+num_2==target:
                return True

    return False

if __name__=="__main__":
    arr = [0, -1, 2, -3, 1]
    target = -2
    print(main(arr, target))  # Output: True

    arr = [1, -2, 1, 0, 5]
    target = 0
    print(main(arr, target))  # Output: False