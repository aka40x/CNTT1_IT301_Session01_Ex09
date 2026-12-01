"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None

    hour_text = text[:2]
    minute_text = text[3:]
    if not hour_text.isdecimal() or not minute_text.isdecimal():
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0

    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1
    return counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid_count = count_by_hour(times)

    peak_hour = 0
    for hour in range(1, 24):
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    skipped = "Bỏ qua " + str(invalid_count) + " dòng lỗi."
    if counts[peak_hour] == 0:
        return "Chưa có đơn hàng hợp lệ. " + skipped

    hour_text = str(peak_hour).zfill(2)
    return ("Giờ cao điểm: " + hour_text + ":00 - " + hour_text + ":59 ("
            + str(counts[peak_hour]) + " đơn). " + skipped)


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))