# AI Engineering notes:

## Chương 1: Introduction to Building AI Applications with Foundation Models

### Overview
- Ý chính: 
    - giới thiệu về những thành phần trong một AI application
    - quy trình phát triển
- Tại sao lại có chương này:
    - Cho biết bức tranh toàn cảnh

### Detail

- Tiền thân của LLM:
    - Masked language model: điền vào chỗ trống của một câu, dựa vào các kí tự trước và sau, use case thường là sentiment analysis và text classification không dùng trong generative
    - Autoregressive language model: mô hình dự đoán từ tiếp theo trong câu, nhưng cần tinh chỉnh để nó trở thành question and answer (dùng Post traning)

- Tại sao LLM scale được: ngắn gọn là do self-supervision, bản chất một câu, một đoạn đã là sample đã label sẵn.

- Chuyển dịch từ LLM sang foundation model (thay vì xử lý text thì phải xử lý được các kiểu dữ liệu khác nhau), nếu chỉ xử lý text thì sẽ giới hạn khả năng ứng dụng của AI

- Từ Foundation model tới AI engineering

- 3 layer của AI stack:
    - Application development
        - AI interface: cung cấp interface cho user dùng, cần quan tâm đến việc extract ngược feedback
        - Prompt engineering, Context construction: cách thiết kế chỉ dẫn, ngữ cảnh để đạt được output tối ưu nhất
        - Evaluation: Cần một phương pháp đánh giá độ hiệu quả của application, do output trả ra là open-ended (không có boundary)
    - Model development
        - Inference Optimization
        - Dataset engineering
        - Modeling & training
        - Evaluation
    - Infrastructure:
        - Compute management
        - Data management
        - Serving
        - Monitoring

- AI engineer khác gì so với ML engineer:
    - ML engineer bản chất là build model và serve model đó
    - AI engieeer dùng model và build application. Jobs của một AI engineer gồm 2 thứ:
        - Tinh chỉnh (adapt)
            - Prompt engineer: tinh chỉnh input đầu vào để đạt được output đầu ra tốt nhất
            - Finetuning: chỉnh trọng số của model
        - Đánh giá (Evaluate): do bản chất output đầu ra của model nó rất đa dạng, linh hoạt nên cần việc đánh giá rất khó

- Training gồm những bước nào:
    - Pre-training: xây model từ con số 0
    - Finetuning: điều chỉnh trọng số từ model được pre-train so sát với context hiện tại, được thực hiện bởi người dùng model để làm application
    - Post-train: giống với finetuning nhưng thực hiện bởi người tham gia vào quá trình pre-train

## Chương 2: Understanding Foundation Models

### Overview
- Ý chính:
    - LLM model được tạo thành như thế nào

- Tại sao lại có chương này:
    - Hiểu foundation model để đưa ra lựa chọn trong system design

- Mối quan hệ với các chương sau:
    - Thiết kế hiện tại khiến model sẽ gặp một vài vấn đề, cách để handle các vấn đề này trong các chương sau
    - Tuỳ thuộc vào các loại model khác nhau mà tầng application sẽ bị ảnh hưởng

### Detail:

1. Data
- Nguồn data phổ biến dành cho training, nhưng những nguồn này được đánh giá là có quá nhiều thông tin rác, các tổ chức AI thường phải chế rule để lọc bớt đống rác này. 
    - https://commoncrawl.org
    - https://arxiv.org/abs/1910.10683v4
- Perfomance của model phụ thuộc rất nhiều vào data của model được train (ngôn ngữ, domain)

2. Model
- Architecture: 
    - seq2seq:
        - Kiến trúc: có 2 components chính: encoder (đọc từng token một, tính ra final hiden state của toàn bộ tokens), decoder (generate ra từng token một)
    - Transformer: 
        - Giải quyết 2 vấn đề của seq2seq:
            - Xử lý tất cả các tokens, mỗi token đóng góp một trọng số thay vì chỉ dựa vào final hiden state (gây mất thông tin)
            - Thay encoder bằng prefill (xử lý tất cả token song song): giảm bottleneck khi đọc input đầu vào
        - Cơ chế attention:
            - Query vector (Q):
            - Key vector (K):
            - Value vector (V)



## Chương 3: Evaluation Methodology

- Ý chính:
    - Phương pháp đánh giá mức dộ chính xác của LLM model
    - Tại sao các phương pháp này work

- Tại sao lại có chương này:
    - Nhấn mạnh vai trò của việc đánh giá và độ khó 

- Mối quan hệ với các chương sau:
    - Cung cấp framework để các chương sau implement

## Chapter 4: Evaluate AI Systems

- Ý chính:
    - Đánh giá mức độ chính xác của LLM model trong ngữ cảnh cụ thể
    - Thiết kế pipeline

- Tại sao lại có chương này:
    - Làm rõ evaluation-driven development

- Mối quan hệ với các chương sau:
    - Cung cấp bộ kiểm thử để khi implement các thành phần còn lại đều có bộ công cụ đánh giá

## Chapter 5: Prompt Engineering

- Ý chính:
    - Thiết kế input đầu vào cho LLM models
    - Cách tấn công hay xảy ra ở bước này
- Tại sao lại có chương này:
    - Để đạt được output tốt nhất, có 3 level có thể tinh chỉnh:
        - instructions -> chương này khai thác ý này
        - context
        - model
- Mối quan hệ với các chương sau:
    - Dần dần sẽ khai thác vào context (chương 6), model (fine tuning chương 7) ở các chương sau

## Chapter 6: RAG and Agents

- Ý chính:
    - Các cách để lấy context ở runtime
- Tại sao lại có chương này:
    - Model cần ngữ cảnh cụ thể để generate output phù hợp nhất
- Mối quan hệ với các chương sau:
    - Hiểu được cách tinh chỉnh context

## Chapter 7: Finetuning

- Ý chính:
    - Các phương pháp fine tuning model
    - Tại sao fine tuning model lại có thể điều chỉnh được hành vi

- Tại sao lại có chương này:
    - Nếu 2 biện pháp can thiệp vào instructions và context không đủ thì lúc này cần can thiệp vào model

- Mối quan hệ với các chương sau:
    - Những vấn đề mà finetuning vẫn chưa giải quyết được, data tệ, chi phí vận hành

## Chapter 8: Dataset Engineering


- Ý chính:
    - Data để dành cho finetune nên trông như thế nào

- Tại sao lại có chương này:
    - Dữ liệu đóng vai trò rất quan trọng trong việc tinh chỉnh model

- Mối quan hệ với các chương sau:
    - Tổng kết ý cho chương 5, 6, 7

## Chapter 9: Inference Optimization

- Ý chính:
    - Computation bottleneck (inbound encode, outbound decode)
    - Các yếu tố để vận hành model hiệu quả nhất (nhanh hơn, rẻ hơn)
- Tại sao lại có chương này:
    - Ứng dụng nào cũng cần tối ưu mặt chi phí và trải nhiệm người dùng
- Mối quan hệ với các chương sau:
    - Tổng kết các yếu tố cơ bản để có AI application

## Chapter 10: AI Engineering Architecture and User Feedback

- Ý chính:
    - Quy trình đi từ kiến trúc đơn giản nhất query-to-model tới kiến trúc phức tạp hơn gồm:
        - (1) enhancing context
        - (2) adding input/output guardrails, 
        - (3) adding model routers and gateways, 
        - (4) reducing latency/costs with exact and semantic caches
        - (5) adding complex agent patterns
        - (6) monitoring, observability, and orchestration
    - Guideline cho việc nhận phản hồi (tường minh và không tường minh), xử lý phản hồi từ người dùng 
- Tại sao lại có chương này:
    - Một hệ thống hoàn chỉnh là gì
    - Lấy feedback để cải thiện hệ thống
- Mối quan hệ với các chương sau:



