package com.autopuls.backend;

import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class RisqueController {

    private final RisqueListener risques;

    public RisqueController(RisqueListener risques) {
        this.risques = risques;
    }

    @GetMapping("/api/risques")
    public Map<Integer, Integer> derniers() {
        return risques.derniers();
    }
}
