package com.autopuls.backend;

import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;
import tools.jackson.databind.json.JsonMapper;

@Component
public class MesureListener {

    private final JsonMapper mapper;

    public MesureListener(JsonMapper mapper) {
        this.mapper = mapper;
    }

    @KafkaListener(topics = "mesures")
    public void lire(String message) {
        Mesure mesure = mapper.readValue(message, Mesure.class);
        String couleur = choisirCouleur(mesure.temperature());
        System.out.println("Voiture " + mesure.voiture() + " : "
                + mesure.temperature() + " degres -> " + couleur);
    }

    private String choisirCouleur(int temperature) {
        if (temperature >= 110) {
            return "ROUGE";
        }
        if (temperature >= 100) {
            return "ORANGE";
        }
        return "VERT";
    }
}
