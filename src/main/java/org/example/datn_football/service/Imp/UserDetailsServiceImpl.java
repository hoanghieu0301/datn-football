package org.example.datn_football.service.Imp;

import org.example.datn_football.entity.auth.User;
import org.example.datn_football.repository.UserRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class UserDetailsServiceImpl implements UserDetailsService {
    @Autowired
    UserRepository userRepository;

    @Override
    @Transactional
    public UserDetails loadUserByUsername(String username) throws UsernameNotFoundException {
        User user = userRepository.findByEmailOrUseName(username)
                .orElseThrow(() -> new UsernameNotFoundException("User Not Found with username or email: " + username));
        return UserDetailsImpl.build(user);
    }
}
