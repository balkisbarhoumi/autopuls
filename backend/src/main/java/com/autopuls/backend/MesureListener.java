package com.autopuls.backend;

import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;
import tools.jackson.databind.json.JsonMapper;

@Component
public class MesureListener {

    private final JsonMapper mapper;
    private final MesureRepository repository;

    public MesureListener(JsonMapper mapper, MesureRepository repository) {
        this.mapper = mapper;
        this.repository = repository;
    }

    @KafkaListener(topics = "mesures")
    public void lire(String message) {
        Mesure mesure = mapper.readValue(message, Mesure.class);
        String couleur = choisirCouleur(mesure.temperature());
        repository.save(new MesureRangee(mesure.voiture(), mesure.temperature(), couleur));
        System.out.println("Rangee : voiture " + mesure.voiture() + " -> " + couleur);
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
