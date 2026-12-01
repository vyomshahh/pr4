print(" ")
print("Welcome to  Data Analyzer and Transformer program !!!")
print(" ")



while True:
    print("Main Menu:")
    print("1. Input Data ")
    print("2. Display Data summary(Built-in functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by threshold (Lambda function)") 
    print("5. Sort Data )")
    print("6. Display Dataset statistics (Returning multiple values )")
    print("7. Exit")
    print( )

    choice = int(input("Please Enter Your Choice:"))
    print()


    if choice < 1 or choice > 7:
            print("Invalid choice, Enter valid choice!")
            continue
    
    if choice == 1:
        print("Input Data")
        print()
        data = input("Enter a list of numbers (comma-separated): ")
        data_list = [int(num.strip()) for num in data.split(",")]
        print("Data has been successfully inputted.")
        print()

    if choice == 2:
        print("Display Data summary(Built-in functions)")
        print()
        if 'data_list' in locals():
            print("Data Summary:")
            print("Minimum:", min(data_list))
            print("Maximum:", max(data_list))
            print("Sum:", sum(data_list))
            print("Average:", sum(data_list) / len(data_list))
        else:
            print("No data available. Please input data first.")
        print()

    if choice == 3:
        print("Calculate Factorial (Recursion)")
        print()
        if 'data_list' in locals():
            def factorial(n):
                if n == 0 or n == 1:
                    return 1
                else:
                    return n * factorial(n - 1)

            for num in data_list:
                print(f"Factorial of {num} is {factorial(num)}")
        else:
            print("No data available. Please input data first.")
        print()

    if choice == 4:
        print("Filter Data by threshold (Lambda function)")
        print()
        if 'data_list' in locals():
            threshold = int(input("Enter the threshold value: "))
            filtered_data = list(filter(lambda x: x > threshold, data_list))
            print(f"Data greater than {threshold}: {filtered_data}")
        else:
            print("No data available. Please input data first.")
        print()

    if choice == 5:
        print("Sort Data")
        print()
        if 'data_list' in locals():
            sorted_data = sorted(data_list)
            print(f"Sorted Data: {sorted_data}")
        else:
            print("No data available. Please input data first.")
        print()

    if choice == 6:
        print("Display Dataset statistics (Returning multiple values )")
        print()
        if 'data_list' in locals():
            def dataset_statistics(data):
                minimum = min(data)
                maximum = max(data)
                total_sum = sum(data)
                average = total_sum / len(data)
                return minimum, maximum, total_sum, average

            min_val, max_val, total_sum, avg = dataset_statistics(data_list)
            print(f"Minimum: {min_val}, Maximum: {max_val}, Sum: {total_sum}, Average: {avg}")
        else:
            print("No data available. Please input data first.")
        print()

    if choice == 7:
        print("Exiting the program. Goodbye!")
        break