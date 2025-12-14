# Naive Bayes on Hadoop (Docker)

Pipeline huấn luyện (TRAIN) và dự đoán (PREDICT) **Naive Bayes Gaussian** bằng **Hadoop Streaming + Python**, chạy trong **Docker container**.

---

## 1. Yêu cầu

* Docker
* Image/container Hadoop đã cài sẵn (`hadoop_all_in_one`)
* Python 3 trong container

---

## 2. Cấu trúc thư mục

```text
naive_bayes/
├── data.csv              # dữ liệu train
├── test.csv              # dữ liệu test
├── train_mapper.py
├── train_reducer.py
├── predict_mapper.py
├── predict_reducer.py
├── train.sh
├── predict.sh
└── README.md
```

---

## 3. Copy code vào container

Chạy **ngoài container (máy host)**:

```bash
docker cp . hadoop_all_in_one:/workspace
```

Vào container:

```bash
docker exec -it hadoop_all_in_one bash
cd /workspace
ls
```

---

## 4. Chạy TRAIN (huấn luyện)

```bash
bash train.sh
```

Kết quả:

* Model được lưu trong HDFS: `/nb/train_out/`
* Model gộp về local container: `model.txt`

---

## 5. Chạy PREDICT (dự đoán)

```bash
bash predict.sh
```

Kết quả:

* Output Hadoop: `/nb/predict_out/`
* File kết quả đã gộp: `result.txt`

Xem nhanh:

```bash
ls
head result.txt
```

---

## 6. Copy kết quả từ container ra máy thật

Chạy **ngoài container**:

```bash
docker cp hadoop_all_in_one:/naive_bayes/result.txt ./result.txt
```

---

## 7. Trường hợp sửa file ở ngoài sau khi đã copy vào container

### Bước 1: Thoát container (nếu đang ở trong)

```bash
exit
```

### Bước 2: Xóa thư mục làm việc cũ trong container

```bash
docker exec hadoop_all_in_one rm -rf /naive_bayes
docker exec hadoop_all_in_one mkdir /naive_bayes
```

👉 Container **sạch**, không còn file cũ

---

### Bước 3: Copy lại toàn bộ code mới

Chạy **ngoài container**:

```bash
docker cp . hadoop_all_in_one:/naive_bayes
```

---

### Bước 4: Vào lại container

```bash
docker exec -it hadoop_all_in_one bash
cd /workspace
ls
```

👉 Thấy `train.sh` phiên bản mới là OK

---

### Bước 5: Chạy lại toàn bộ pipeline

```bash
bash train.sh
bash predict.sh
```

---

## 8. Ghi chú quan trọng (Bản chất Hadoop)

* Hadoop **luôn ghi output ra thư mục**, không ghi trực tiếp file
* `result.txt` được tạo nhờ:

```bash
hdfs dfs -getmerge /nb/predict_out result.txt
```

* Bash script chỉ là **người điều phối**, không phải Hadoop

---

## 9. Tổng kết pipeline

```text
data.csv
  ↓
train_mapper → train_reducer → model.txt
  ↓
test.csv
  ↓
predict_mapper → predict_reducer → result.txt
```

---

✅ Project phù hợp để học:

* Hadoop Streaming
* MapReduce mindset
* Triển khai ML cổ điển trên Big Data

---

**Author:** Phan Anh
