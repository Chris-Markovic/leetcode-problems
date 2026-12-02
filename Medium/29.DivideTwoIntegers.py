#My solution: time complexity O((log n)^2) - My first approach was by adding the divisor together one by one until i reached
#The dividend, but it was very inefficient for large inputs, so I used this approach instead: 

class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        result = 0

        if dividend == -2**31 and divisor == -1: 
            return 2**31 - 1

        if str(dividend)[0] == "-" and str(divisor)[0] == "-": #if both negative then result is positive so I dont need to convert at return
            dividend = abs(dividend)
            divisor = abs(divisor)
            negative = False
        #if only one is negative, result is negative so negative = True to convert at return
        elif str(dividend)[0] == "-":
            negative = True
            dividend = abs(dividend)

        elif str(divisor)[0] == "-":
            negative = True
            divisor = abs(divisor)
        else:
            negative = False

        while dividend >= divisor: #I double it until the next doubling would be higher than what is left of the dividend
            count = divisor
            times = 1
            while count + count <= dividend:
                count += count
                times += times
            dividend -= count #I then subtract the biggest doubled value at once and add how many divisors it was to the result
            result += times

        if negative: # If the answer would be negative, I return the original number and subtract double the value, which switches it to negative
            return result - (result + result)
        else:
            return result