# 1) Polymorphism: vòng lặp `for hero in team_heroes: hero.use_ultimate()` gọi cùng 1 interface
#    nhưng mỗi lớp (`Mage`, `Assassin`) thực thi khác nhau.
# 2) Với NotImplementedError: `Assassin` vẫn được tạo, lỗi xuất hiện khi gọi `use_ultimate()`
#    trong vòng lặp (lúc giao tranh) — báo lỗi muộn gây crash runtime và trải nghiệm tệ.
# 3) Với `@abstractmethod`: lỗi sẽ nổ ngay khi cố tạo instance của lớp con thiếu override
#    (tức là lúc loading/khởi tạo), không phải khi giao tranh.
# 4) Fail Fast: ABC ép buộc kiểm tra sớm, phát hiện lỗi lúc khởi tạo thay vì runtime, giúp ổn định hệ thống.
from abc import ABC, abstractmethod


class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass


class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()
