# defines bubble sort algorithm for the sorter visualizer
def bubble_steps(A):

    # keeps track of whether anything got swapped on the last pass
    unsorted = True
    i = len(A) - 1
    while unsorted and i > 0:
        unsorted = False

        # goes through the unsorted part and compares each pair of neighbours
        for t in range(1, i + 1):
            checked_index = t - 1
            yield ("compare", (checked_index, t), 1, 0)

            # if the left value is bigger than the right value, swap them
            if A[checked_index] > A[t]:
                unsorted = True
                A[checked_index], A[t] = A[t], A[checked_index]
                yield ("swap", (checked_index, t), 0, 2)
        
        # the biggest value is now at the end, so the next pass can stop one earlier
        i = i - 1

# defines selection sort algorithm for the sorter visualizer
def selection_steps(A):

    # goes through each position in the list
    for i in range(len(A) - 1):
        smallest = i

        # looks through the rest of the list for the smallest value
        for t in range(i + 1, len(A)):
            yield ("compare", (smallest, t), 1, 0)
            if A[smallest] > A[t]:
                smallest = t
            
        # swaps the smallest value into position if it isn't already there
        if smallest != i:
            A[i], A[smallest] = A[smallest], A[i]
            yield ("swap", (i, smallest), 0, 2)

# defines insertion sort algorithm for the sorter visualizer
def insertion_steps(A):

    # goes through the list starting from the second value
    for i in range(1, len(A)):

        # saves the value that is being inserted
        key = A[i]
        t = i - 1

        # moves the value left until the one before it is not bigger
        while t >= 0:
            yield ("compare", (t, t + 1), 1, 0)
            if A[t] <= key:
                break
            A[t], A[t + 1] = A[t + 1], A[t]
            yield ("move", (t, t + 1), 0, 1)
            t -= 1
        
        # puts the value in its final spot
        A[t + 1] = key
        yield ("place", (t + 1,), 0, 1)

# defines merge sort algorithm for the sorter visualizer
def merge_steps(A):

    # defines the function that merges two sorted halves together
    def merge_part(left, right, left_indices, right_indices):
        result = []
        result_indices = []
        i = 0
        j = 0

        # compares the front of each half and adds the smaller one to the result
        while i < len(left) and j < len(right):
            yield ("compare", (left_indices[i], right_indices[j]), 1, 0)
            if left[i] <= right[j]:
                result.append(left[i])
                result_indices.append(left_indices[i])
                i += 1
            else:
                result.append(right[j])
                result_indices.append(right_indices[j])
                j += 1

        # adds any values left over in the left half
        while i < len(left):
            result.append(left[i])
            result_indices.append(left_indices[i])
            i += 1

        # adds any values left over in the right half
        while j < len(right):
            result.append(right[j])
            result_indices.append(right_indices[j])
            j += 1

        return result, result_indices

    # defines the function that splits the list in half and sorts each half
    def sort_part(part, indices):

        # a list with 1 value or less is already sorted
        if len(part) <= 1:
            return part, indices

        # splits the list at the middle and sorts both halves
        mid = len(part) // 2
        left, left_indices = yield from sort_part(part[:mid], indices[:mid])
        right, right_indices = yield from sort_part(part[mid:], indices[mid:])

        # merges the two sorted halves
        result, result_indices = yield from merge_part(left, right, left_indices, right_indices)

        # writes the merged result back into the displayed list
        for t in range(len(result)):
            A[indices[t]] = result[t]
            yield ("write", (indices[t],), 0, 1)
        return result, indices

    # sorts a copy of the list so the displayed list only changes when values are written
    yield from sort_part(A.copy(), list(range(len(A))))

# defines quick sort algorithm for the sorter visualizer
def quick_steps(A):

    # defines the function that splits the list around a pivot and sorts each side
    def sort_part(part, indices):

        # a list with 1 value or less is already sorted
        if len(part) <= 1:
            return part, indices

        # picks the middle value as the pivot
        pivot = part[len(part) // 2]
        # makes lists for the values smaller than, equal to, and bigger than the pivot
        left = []
        middle = []
        right = []
        left_indices = []
        middle_indices = []
        right_indices = []

        # puts each value into the correct list
        for i in range(len(part)):
            yield ("compare", (indices[i], indices[len(part) // 2]), 1, 0)
            if part[i] < pivot:
                left.append(part[i])
                left_indices.append(indices[i])
            elif part[i] == pivot:
                middle.append(part[i])
                middle_indices.append(indices[i])
            else:
                right.append(part[i])
                right_indices.append(indices[i])

        # sorts the smaller and bigger lists
        left, left_indices = yield from sort_part(left, left_indices)
        right, right_indices = yield from sort_part(right, right_indices)
        
        # joins the three lists back together in order
        result = left + middle + right
        result_indices = left_indices + middle_indices + right_indices

        # writes the sorted values back into the displayed list
        for i in range(len(result)):
            A[indices[i]] = result[i]
            yield ("write", (indices[i],), 0, 1)
        return result, result_indices

    # sorts a copy of the list so the displayed list only changes when values are written
    yield from sort_part(A.copy(), list(range(len(A))))


# stores the name of each sort with its function for the dropdown menu
SORT_GENERATORS = {
    "Bubble Sort": bubble_steps,
    "Selection Sort": selection_steps,
    "Insertion Sort": insertion_steps,
    "Merge Sort": merge_steps,
    "Quick Sort": quick_steps,
}