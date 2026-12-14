words={ 1000:'THOUSAND', 100:'HUNDRED', 90:'NINTY', 80:'EIGHTY', 70:'SEVENTY', 60:'SIXTY', 50:'FIFTY' , 40:'FORTY', 30:'THIRTY', 20:'TWENTY', 19:'NINETEEN', 18:'EIGHTEEN', 17:'SEVENTEEN', 16:'SIXTEEN', 15:'FIFTEEN', 14:'FOURTEEN', 13:'THIRTEEN' , 12:'TWELVE' , 11:'ELEVEN' , 10:'TEN', 9:'NINE', 8:'EIGHT', 7:'SEVEN', 6:'SIX' , 5:'FIVE', 4:'FOUR', 3:'THREE', 2:'TWO', 1:'ONE'
}
num=int(input())
num1=num
num2=0
res=""
if num1>=1000:
    num2=num1//1000
    num4 = 0
    if num2 > 20 and num2 % 10 != 0:
        num4 = num1 // 10000
        num2 = (num1 // 1000)% 10
        res+=words[num4*10]+" "+words[num2]+" THOUSAND"
    else:

        res+=words[num2]+" THOUSAND"
num1=num1%1000
if num1>=100:
    num2=num1//100
    res+=" "+words[num2]+" HUNDRED"
num1=num1%100
if num1<=20 and num1>0:
    res+=" "+words[num1]
elif num1>20:
    num2=num1//10
    res+=" " +words[num2*10]
    num1=num1%10
    if num1>0:
        res+=" "+words[num1]
print(res)