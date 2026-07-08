#Counting Sort
# We use counting sort when we have a small range of input values. It is an efficient sorting algorithm that works by counting the number of occurrences of each unique element in the input array and then using that information to determine the position of each element in the sorted output array.
# The counting sort algorithm has a time complexity of O(n + k), where n is the number of elements in the input array and k is the range of the input values. It is a stable sorting algorithm, meaning that it preserves the relative order of equal elements.
# The counting sort algorithm is not a comparison-based sorting algorithm, and it is not suitable for sorting large datasets with a wide range of input values. However, it can be very efficient for sorting small datasets with a limited range of input values, such as sorting integers or characters.

def counting_sort(arr):
    # Find the maximum element in the input array
    max_element = max(arr)

    # Create a count array to store the count of each unique object
    count = [0] * (max_element + 1)

    # Count each element in the input array and store the count in the count array
    for num in arr:
        count[num] += 1

    # Build the output array using the count array
    output = []
    for i in range(max_element + 1):
        while count[i] > 0:
            output.append(i)
            count[i] -= 1

    return output
num = [4, 2, 2, 8, 3, 3, 1]
sorted_num = counting_sort(num)
print("Sorted array:", sorted_num)