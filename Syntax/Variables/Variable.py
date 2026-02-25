# Python không khai báo kiểu dữ liệu phía trước tên biến, khi gán giá trị cho biến thì python tự động hiểu là kiểu dữ liệu gì
# int a = 3 -> SAI
# a = 3 -> ĐÚNG

# Khai báo kiểu gán tên biến là 1 kiểu gì đó tùy ý
number1 = 22
string2 = "nam"
numFloat = 3.2
print(number1)
print(string2)

# Có thể khai báo gán 1 kiểu dữ liệu
string1 = str("nam" + "viet")
numInt = int(3 + 5)
numFl = float(3.2)
print(numInt)

# Từ 1 mảng, có thể gán giá trị của từng phần tử trong mảng cho từng biến, NHƯNG số lượng phần tử trong mảng phải bằng số lượng biến, không bằng sẽ gặp lỗi
x = "sss"
cars = ['Volvo', 'CRV', 'Honda']
x, y ,z = cars
print(x)
print(y)
print(z)

# Dùng từ khóa global để bên ngoài hàm có thể dùng biến 'x'
def ra():
    global x
    x = "sd"
ra()
print(x)