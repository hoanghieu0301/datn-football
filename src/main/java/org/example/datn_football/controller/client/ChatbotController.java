package org.example.datn_football.controller.client;

import lombok.RequiredArgsConstructor;
import org.example.datn_football.dto.request.ChatbotRequest;
import org.example.datn_football.service.ChatbotService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/chatbot")
@RequiredArgsConstructor
public class ChatbotController {

    private final ChatbotService chatbotService;

    @PostMapping("/ask")
    public ResponseEntity<Map<String, String>> ask(@RequestBody ChatbotRequest request) {
        String reply = chatbotService.ask(request);
        return ResponseEntity.ok(Map.of("reply", reply));
    }
}
