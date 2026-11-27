package org.example.datn_football.repository;

import org.example.datn_football.entity.auth.ERole;
import org.example.datn_football.entity.auth.Role;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface RoleRepository extends JpaRepository<Role, Long> {
    Role findByName(ERole name);
}
