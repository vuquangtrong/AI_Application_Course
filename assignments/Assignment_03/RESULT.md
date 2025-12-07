# AI-Powered Meeting Summarizer Using Azure OpenAI API

Run:

``` bash
python3 generate_summary.sh
```

Output:

``` txt
Transcript:
    [10:02 AM - Project Sync Meeting]
    Anna: Chào mọi người, hôm nay mình sẽ cập nhật tiến độ dự án AI chatbot.
    Minh: Backend đã xong phần xử lý intent, còn API thì đang test.
    Trang: Bên frontend mình gặp chút lỗi khi hiển thị gợi ý từ chatbot, sẽ fix hôm nay.
    Anna: Tốt rồi. Nhớ cập nhật trên Jira trước chiều nhé. Có gì blocker không?
    Minh: Không có gì lớn.
    Trang: Mình cần thêm access từ devops.
    Anna: Ok, mình sẽ nhờ Huy cấp cho.

Summary:
- **Key points:**
  - Dự án AI chatbot đang được cập nhật tiến độ.
  - Backend đã hoàn thành phần xử lý intent, API đang trong giai đoạn test.
  - Frontend gặp lỗi khi hiển thị gợi ý từ chatbot, sẽ được sửa trong ngày.
  - Không có vấn đề lớn gây cản trở tiến độ.
  - Trang cần thêm quyền truy cập từ đội devops.

- **Decisions:**
  - Trang sẽ sửa lỗi frontend trong ngày hôm nay.
  - Anna sẽ nhờ Huy cấp quyền truy cập cho Trang.

- **Action items:**
  - Minh tiếp tục test API.
  - Trang fix lỗi hiển thị gợi ý chatbot.
  - Anna cập nhật tiến độ trên Jira trước chiều.
  - Anna liên hệ Huy để cấp quyền truy cập cho Trang.
```

``` txt
Transcript:
Anna: So, summer’s coming fast—any ideas where we should go this year?
Ben: I was thinking about the beach. Maybe Da Nang? It’s got great food and a nice vibe.
Clara: Da Nang’s nice, but we went there last year. How about something cooler, like Sapa?
Anna: Hmm, mountains sound great. I’ve been wanting to see the rice terraces again.
Ben: True, but Sapa can be crowded. What if we go to Ha Giang instead?
Clara: Oh, that’s a good idea! The scenery there is amazing, and fewer tourists too.
Anna: I like that. We could rent motorbikes and ride through the mountain loops.
Ben: Perfect! And we can stay in a homestay for a local experience.
Clara: Sounds like a plan. Let’s check dates and book soon before it gets busy.
Anna: Deal! Ha Giang it is for our summer adventure.

Summary:
- Key Points:
  - Discussion about summer vacation destination.
  - Initial suggestion: Da Nang for beach, food, and vibe.
  - Alternative suggestions: Sapa for cooler mountain experience and rice terraces.
  - Final suggestion: Ha Giang for scenic mountains, fewer tourists, and motorbike loops.
  - Preference for homestay accommodation to experience local culture.

- Decisions:
  - Choose Ha Giang as the summer vacation destination.
  - Plan to rent motorbikes and stay in a homestay.

- Action Items:
  - Check available dates for the trip.
  - Book accommodations and transportation soon to avoid busy season.
```

``` txt
Transcript: Lan: Cuối tuần này cậu có rảnh không? Mình định đi xem phim.
Minh: Ừ, mình cũng đang muốn đi. Cậu định đi ngày nào?
Lan: Mình nghĩ thứ Bảy chiều đi là hợp lý, đỡ đông hơn tối Chủ Nhật.
Minh: Nghe cũng được, nhưng chiều thứ Bảy mình có việc. Tối thứ Bảy thì sao?
Lan: Tối thứ Bảy cũng ổn, mình rảnh sau 7 giờ.
Minh: Vậy mình đặt vé suất 7 rưỡi nhé. Cậu muốn xem phim gì?
Lan: Có phim hành động mới ra, “Biệt đội mãnh hổ”, nghe nói rất hay.
Minh: Tuyệt! Mình cũng thích thể loại đó.
Lan: Vậy chốt nhé, tối thứ Bảy, suất 7 rưỡi.
Minh: Ok, để mình đặt vé luôn cho chắc!

Summary:
- **Key Points:**
  - Lan muốn đi xem phim vào cuối tuần.
  - Lan đề xuất đi vào chiều thứ Bảy để tránh đông.
  - Minh không rảnh chiều thứ Bảy, đề xuất đi tối thứ Bảy.
  - Lan đồng ý đi tối thứ Bảy sau 7 giờ.
  - Hai người thống nhất xem phim hành động mới “Biệt đội mãnh hổ”.
  - Suất chiếu được chọn là 7 giờ rưỡi tối thứ Bảy.

- **Decisions:**
  - Đi xem phim vào tối thứ Bảy.
  - Xem phim “Biệt đội mãnh hổ” lúc 7 giờ rưỡi.

- **Action Items:**
  - Minh sẽ đặt vé xem phim suất 7 giờ rưỡi tối thứ Bảy.
```

``` txt
Transcript:
Jake: Hey, do you know where I can find a local dealer for car parts around here?
Emma: Hmm, not sure. Are you looking for genuine parts or just affordable ones?
Jake: Preferably genuine. I need some for my Honda Civic.
Emma: Got it. Have you checked the Honda dealership downtown? They usually have everything in stock.
Jake: Yeah, but their prices are kind of high. I was hoping for something local but not too expensive.
Emma: In that case, try “AutoPro Garage” on Maple Street. They’re local and have good reviews.
Jake: Oh really? I think I’ve seen that place. Do they sell parts directly?
Emma: Yep, and they can install them too if you need.
Jake: That’s perfect. I’ll stop by this weekend.
Emma: Cool! Tell me how it goes — I might need some parts soon too.

Summary:
- **Key Points:**
  - Jake is looking for a local dealer for genuine car parts for his Honda Civic.
  - Emma suggests checking the Honda dealership downtown but acknowledges their high prices.
  - Emma recommends “AutoPro Garage” on Maple Street as a local option with good reviews.
  - AutoPro Garage sells parts directly and offers installation services.

- **Decisions:**
  - Jake will visit AutoPro Garage this weekend to look for the needed parts.

- **Action Items:**
  - Jake to visit AutoPro Garage and report back to Emma on his experience.
  - Emma to consider getting parts from AutoPro Garage in the future.
```
