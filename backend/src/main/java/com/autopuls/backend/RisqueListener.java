package com.autopuls.backend;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;
import tools.jackson.databind.json.JsonMapper;

@Component
public class RisqueListener {

    private final JsonMapper mapper;

    // Pour chaque voiture, son dernier risque
    private final Map<Integer, Integer> derniers = new ConcurrentHashMap<>();

    public RisqueListener(JsonMapper mapper) {
        this.mapper = mapper;
    }

    @KafkaListener(topics = "risques")
    public void lire(String message) {
        Risque risque = mapper.readValue(message, Risque.class);
        derniers.put(risque.voiture(), risque.risque());
    }

    public Map<Integer, Integer> derniers() {
        return derniers;
    }
}
