package com.autopuls.backend;

import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;

public interface MesureRepository extends JpaRepository<MesureRangee, Long> {

    List<MesureRangee> findTop20ByOrderByIdDesc();
}
