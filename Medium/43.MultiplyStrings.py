#My solution: time complexity O(m+n), I multiply the digits one by one from the right and hanlde carry, adding results to a list of all 0's
#then I mconvert it to a string and remove leading zeros


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        #Exception cases
        if num1 == "0" or num2 == "0":
            return "0"
        elif num1 == "1":
            return num2
        elif num2 == "1":
            return num1

        
        m = len(num1)
        n = len(num2)

        result = [0] * (m+n) #it can only have m+n digits at most

        for i in range(m-1,-1,-1): #Each number in m from right to left
            for j in range(n-1,-1,-1): #Each number in n from right to left
                digit1 = int(num1[i])
                digit2 = int(num2[j])

                product = digit1 * digit2
                total = product + result[i + j + 1] #add what's already in that position

                result[i + j + 1] = total % 10 #keep the last digit to handle carry
                result[i + j] += total // 10 #carry the rest one position left
        

        #Remove leading zeros and create string from list of nums
        result_str = ""
        leading_zero = True
        for num in result:
            if num != 0:
                leading_zero = False
            if leading_zero == True:
                pass
            else:
                result_str += str(num)
        
    
        return result_str
