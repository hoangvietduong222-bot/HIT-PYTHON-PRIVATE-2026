import numpy as np


def main():
    # ==================== Bài 1 · Tạo và đọc mảng điểm ====================
    print("=== Bài 1 · Tạo và đọc mảng điểm ===")
    raw_scores = [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]]
    scores = np.array(raw_scores, dtype=float)
    git_scores = scores[:, 1]

    print("Shape:", scores.shape)
    print("Số chiều (ndim):", scores.ndim)
    print("Số phần tử (size):", scores.size)
    print("Cột Git:", git_scores)

    # ==================== Bài 2 · Tính trung bình và lọc điểm ====================
    print("\n=== Bài 2 · Tính trung bình và lọc điểm ===")
    student_means = scores.mean(axis=1)
    subject_means = scores.mean(axis=0)
    high_scores = scores[scores >= 8]

    print("Trung bình mỗi học viên:", student_means)
    print("Trung bình mỗi môn:", subject_means)
    print("Các điểm từ 8 trở lên:", high_scores)

    # ==================== Bài 3 · Đổi đơn vị nhiệt độ ====================
    print("\n=== Bài 3 · Đổi đơn vị nhiệt độ ===")
    celsius = np.array([25, 27, 26, 30, 28, 24, 29], dtype=float)
    mean_c = celsius.mean()
    min_c = celsius.min()
    max_c = celsius.max()
    fahrenheit = celsius * 9 / 5 + 32

    print("Nhiệt độ trung bình (°C):", mean_c)
    print("Nhiệt độ thấp nhất (°C):", min_c)
    print("Nhiệt độ cao nhất (°C):", max_c)
    print("Mảng nhiệt độ (°F):", fahrenheit)


if __name__ == "__main__":
    main()
