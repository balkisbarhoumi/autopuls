package com.autopuls.backend;

import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class MesureController {

    private final MesureRepository repository;

    public MesureController(MesureRepository repository) {
        this.repository = repository;
    }

    @GetMapping("/api/mesures")
    public List<MesureRangee> dernieres() {
        return repository.findTop20ByOrderByIdDesc();
    }
}
