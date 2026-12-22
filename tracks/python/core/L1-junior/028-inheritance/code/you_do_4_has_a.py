class ParkingLot:
    def __init__(self, capacity):
        self.capacity = capacity
        self.plates = []

    def park(self, plate):
        if len(self.plates) >= self.capacity:
            raise ValueError("bãi đã đầy")
        self.plates.append(plate)


lot = ParkingLot(1)
for plate in ["59A-111", "51G-222"]:
    try:
        lot.park(plate)
    except ValueError as error:
        print("Lỗi:", error)
    else:
        print("Đã gửi", plate)
