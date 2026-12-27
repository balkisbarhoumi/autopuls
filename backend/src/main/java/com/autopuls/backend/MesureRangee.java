package com.autopuls.backend;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import java.time.Instant;

@Entity
@Table(name = "mesures")
public class MesureRangee {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private int voiture;
    private int temperature;
    private String couleur;
    private Instant recueLe;

    protected MesureRangee() {
    }

    public MesureRangee(int voiture, int temperature, String couleur) {
        this.voiture = voiture;
        this.temperature = temperature;
        this.couleur = couleur;
        this.recueLe = Instant.now();
    }

    public Long getId() { return id; }
    public int getVoiture() { return voiture; }
    public int getTemperature() { return temperature; }
    public String getCouleur() { return couleur; }
    public Instant getRecueLe() { return recueLe; }
}
