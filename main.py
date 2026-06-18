# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Lỗi 1: Bỏ quên hàm super()
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

# --- KỊCH BẢN MATCHMAKING LỖI ---
# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử >
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")


# Dòng print(f"Chiến binh {w1.name} xuất trận!") đang bị lỗi bởi vì trong def__init_ nó chưa khai báo self.name nên khi print ra nó sẽ bị lỗi AttributeError
# Lập trình viên đã thiếu lời gọi đến hàm khởi tạo của lớp cha
# Nếu không dùng super().__init_(..).Có thể gọi trực tiếp tên lớp cha. Kém linh hoạt khi thay đổi cấu trúc kế thừa.Gây vấn đề trong đa kế thừa (multiple inheritance).super() xử lý chuỗi kế thừa tốt hơn.
#  Sau khi sửa Lỗi 1, chương trình chạy đến if w1 > w2: sẽ báo lỗi TypeError :  '>' not supported between instances of 'Warrior' and 'Warrior'
#  Tại sao dấu > lại vô tác dụng với 2 đối tượng tự định nghĩa. Tại vì toán tử > trong Python thực chất gọi phương thức đặc biệt
# Cần thêm Magic Method nào để > hoạt động __gt__ phương thức này nhận 2 tham số: self: đối tượng bên trái (w1), other: đối tượng bên phải (w2)


# Sửa code 
class Character: 
    def __init__(self, name, hp, attack_power):
         self.name = name 
         self.hp = hp 
         self.attack_power = attack_power 
         
class Warrior(Character): 
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power) 
        self.bonus_armor = bonus_armor 
    def get_total_power(self):
        return self.attack_power + self.bonus_armor 
    def __gt__(self, other): 
        return self.get_total_power() > other.get_total_power() 
    w1 = Warrior("Arthur", 1000, 150, 50) 
    w2 = Warrior("Lancelot", 900, 180, 10) 
    print(f"Chiến binh {w1.name} xuất trận!") 

    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!") 
    else: 
        print(f"{w2.name} mạnh hơn hoặc hòa!")






