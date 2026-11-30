package org.example.datn_football.dto.request;

import lombok.Data;
import java.util.List;

@Data
public class ChatbotRequest {
    private String message;
    private Double latitude;
    private Double longitude;
    private List<ChatMessage> history;

    @Data
    public static class ChatMessage {
        private String role; // "user" or "model"
        private String text;
    }
}
