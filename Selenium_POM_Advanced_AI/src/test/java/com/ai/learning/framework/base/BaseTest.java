package com.ai.learning.framework.base;

import com.ai.learning.framework.config.ConfigManager;
import com.ai.learning.framework.driver.DriverFactory;
import org.openqa.selenium.WebDriver;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;

public abstract class BaseTest {
    protected WebDriver driver;
    protected ConfigManager config;

    @BeforeMethod(alwaysRun = true)
    public void setUp() {
        config = ConfigManager.getInstance();
        driver = DriverFactory.createDriver(config.getBrowser());
        driver.get(config.getBaseUrl());
    }

    @AfterMethod(alwaysRun = true)
    public void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }
}
