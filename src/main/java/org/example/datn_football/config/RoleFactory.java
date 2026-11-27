package org.example.datn_football.config;

import org.example.datn_football.entity.auth.ERole;
import org.example.datn_football.entity.auth.Role;
import org.example.datn_football.exception.RoleNotFoundException;
import org.example.datn_football.repository.RoleRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@Component
public class RoleFactory {
    @Autowired
    RoleRepository roleRepository;

    public Role getInstance(String role) throws RoleNotFoundException {
        switch (role) {
            case "admin" -> {
                return roleRepository.findByName(ERole.ROLE_ADMIN);
            }
            case "manager" -> {
                return roleRepository.findByName(ERole.ROLE_MANAGER);
            }
            case "employee" -> {
                return roleRepository.findByName(ERole.ROLE_EMPLOYEE);
            }
            case "user" -> {
                return roleRepository.findByName(ERole.ROLE_USER);
            }
            default -> throw  new RoleNotFoundException("No role found for " +  role);
        }
    }
}
