package com.ai.learning.framework.config;

import java.io.IOException;
import java.io.InputStream;
import java.util.Locale;
import java.util.Properties;

public final class ConfigManager {
    private static final ConfigManager INSTANCE = new ConfigManager();
    private static final String CONFIG_FILE = "config.properties";

    private final Properties properties;

    private ConfigManager() {
        properties = new Properties();
        loadProperties();
    }

    public static ConfigMa nager getInstance() {
        return INSTANCE;
    }

    private void loadProperties() {
        try (InputStream inputStream = getClass().getClassLoader().getResourceAsStream(CONFIG_FILE)) {
            if (inputStream != null) {
                properties.load(inputStream);
            }
        } catch (IOException e) {
            throw new RuntimeException("Unable to load configuration file: " + CONFIG_FILE, e);
        }
    }

    public String get(String key, String defaultValue) {
        String value = resolveValue(key);
        return value == null || value.isBlank() ? defaultValue : value.trim();
    }

    public String getBaseUrl() {
        return get("base.url", "https://login.salesforce.com");
    }

    public String getBrowser() {
        return get("browser", "chrome").toLowerCase(Locale.ROOT);
    }

    public String getUsername() {
        return resolveValue("username");
    }

    public String getPassword() {
        return resolveValue("password");
    }

    private String resolveValue(String key) {
        String value = properties.getProperty(key);
        if (value == null || value.isBlank()) {
            value = System.getProperty(key);
        }
        if (value == null || value.isBlank()) {
            value = System.getenv(key.toUpperCase(Locale.ROOT).replace('.', '_'));
        }
        if (value == null || value.isBlank()) {
            value = System.getenv(key.toLowerCase(Locale.ROOT).replace('.', '_'));
        }
        if (value != null && value.startsWith("${") && value.endsWith("}")) {
            String envName = value.substring(2, value.length() - 1);
            String envValue = System.getenv(envName);
            if (envValue != null) {
                return envValue;
            }
        }
        return value == null ? "" : value.trim();
    }
}
