package com.autopuls.backend;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.mockito.ArgumentCaptor;
import tools.jackson.databind.json.JsonMapper;

class MesureListenerTest {

    private final MesureRepository repository = mock(MesureRepository.class);
    private final MesureListener listener =
            new MesureListener(JsonMapper.builder().build(), repository);

    @ParameterizedTest
    @CsvSource({"99, VERT", "100, ORANGE", "109, ORANGE", "110, ROUGE"})
    void rangeLaMesureAvecLaBonneCouleur(int temperature, String couleur) {
        listener.lire("{\"voiture\": 3, \"temperature\": " + temperature + "}");

        ArgumentCaptor<MesureRangee> rangee = ArgumentCaptor.forClass(MesureRangee.class);
        verify(repository).save(rangee.capture());
        assertEquals(3, rangee.getValue().getVoiture());
        assertEquals(couleur, rangee.getValue().getCouleur());
    }
}
