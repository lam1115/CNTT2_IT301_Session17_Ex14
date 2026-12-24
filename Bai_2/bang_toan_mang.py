"""Bảng giờ khởi hành toàn mạng FUTA: gộp lịch của nhiều bến, hai giải pháp."""


def merge(left, right):
    """Có sẵn. Trộn hai list (giờ, mã bến) đã xếp theo giờ; cùng giờ thì phần tử của left trước; trả list mới."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_schedules_v1(schedules):
    """Gộp mọi lịch bến (mỗi lịch đã xếp theo giờ) thành list mới đã xếp; cùng giờ thì bến đứng trước trong schedules trước."""
    if len(schedules) == 0:
        return []

    # Sao chép lịch của bến đầu tiên
    result = schedules[0][:]

    # Gộp lần lượt lịch các bến còn lại
    for i in range(1, len(schedules)):
        result = merge(result, schedules[i])

    return result


def merge_schedules_v2(schedules):
    """Như merge_schedules_v1 nhưng làm theo cách khác."""
    if len(schedules) == 0:
        return []

    current = [schedule[:] for schedule in schedules]

    while len(current) > 1:
        merged = []
        for i in range(0, len(current) - 1, 2):
            result = merge(current[i], current[i + 1])
            merged.append(result)

        if len(current) % 2 == 1:
            merged.append(current[-1])

        current = merged

    return current[0]


def network_board(schedules):
    """Dòng tóm tắt bảng toàn mạng, dùng giải pháp đã chọn."""
    if len(schedules) == 0:
        return "Không có bến"

    result = merge_schedules_v2(schedules)

    if len(result) == 0:
        return "Không có chuyến"

    earliest = result[0]
    latest = result[-1]

    return (
        f"Bảng toàn mạng: {len(result)} chuyến, "
        f"sớm nhất {earliest[0]} ({earliest[1]}), "
        f"muộn nhất {latest[0]} ({latest[1]})"
    )


if __name__ == "__main__":
    schedules = [
        [("05:30", "MĐ"), ("09:15", "MĐ"), ("22:00", "MĐ")],
        [("05:30", "MT"), ("13:00", "MT")],
        [("07:00", "AS"), ("22:00", "AS"), ("23:30", "AS")],
    ]
    v1, v2 = merge_schedules_v1(schedules), merge_schedules_v2(schedules)
    print(v1 == v2, "|", ", ".join(t + " " + s for t, s in v2))
    print(network_board(schedules))
    print(network_board([]), "|", network_board([[], []]))
