# Assignment 1

def count_even_num(arr,size):
    count = 0
    for i in range(size):
        if arr[i] % 2 == 0:
            count+=1
    return count


def main():
    # Intialize the arrays here
     foo = [0,1,2,3,4]
     bar  = [i for i in range(100)]

     print("The number of even numbers in foo is:")
     print(count_even_num(foo,len(foo)))

     print("The number of even numbert is bar is:")
     print(count_even_num(bar,len(bar)))

if __name__ == "__main":
    main()

