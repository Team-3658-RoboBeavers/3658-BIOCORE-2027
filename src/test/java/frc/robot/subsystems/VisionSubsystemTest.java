package frc.robot.subsystems;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import frc.robot.Constants;
import java.util.List;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.wpilib.hardware.hal.HAL;
import org.wpilib.telemetry.MockTelemetryBackend;
import org.wpilib.telemetry.TelemetryRegistry;

class VisionSubsystemTest {
  @AfterEach
  void resetTelemetry() {
    TelemetryRegistry.reset();
  }

  @Test
  void staleThresholdAndFrameAge() {
    assertFalse(VisionSubsystem.isReceiving(10.0, Double.NEGATIVE_INFINITY), "Never received");
    assertTrue(VisionSubsystem.isReceiving(10.0, 9.5));
    assertTrue(VisionSubsystem.isReceiving(10.0, 10.0 - VisionSubsystem.STALE_SECONDS));
    assertFalse(VisionSubsystem.isReceiving(10.0, 8.9), "Older than the stale threshold");

    assertEquals(
        VisionSubsystem.NO_FRAME_YET,
        VisionSubsystem.frameAgeSeconds(10.0, Double.NEGATIVE_INFINITY));
    assertEquals(0.25, VisionSubsystem.frameAgeSeconds(10.0, 9.75), 1e-9);
  }

  @Test
  void publishesHealthForAllFourCamerasWithNoCoprocessors() {
    assertTrue(HAL.initialize());
    TelemetryRegistry.reset();
    var telemetry = new MockTelemetryBackend();
    TelemetryRegistry.registerBackend("", telemetry);

    try (var vision = new VisionSubsystem()) {
      vision.updateInputs();

      // No Orange Pis are connected during tests, so every camera reports "not receiving".
      for (String name :
          List.of(
              Constants.Vision.FRONT_NAME,
              Constants.Vision.REAR_NAME,
              Constants.Vision.LEFT_NAME,
              Constants.Vision.RIGHT_NAME)) {
        String prefix = "/Vision/" + name + "/";
        assertEquals(
            Boolean.FALSE,
            telemetry.getLastValue(prefix + "receivingFrames", Boolean.class),
            name);
        assertEquals(
            VisionSubsystem.NO_FRAME_YET,
            telemetry.getLastValue(prefix + "frameAgeSeconds", Double.class),
            name);
      }
      // The mock records strings as LogStringValue(value, typeString).
      assertEquals(
          "Orange Pi A",
          telemetry.getLastValue("/Vision/" + Constants.Vision.FRONT_NAME + "/processor",
              MockTelemetryBackend.LogStringValue.class).value());
      assertEquals(
          "Orange Pi B",
          telemetry.getLastValue("/Vision/" + Constants.Vision.RIGHT_NAME + "/processor",
              MockTelemetryBackend.LogStringValue.class).value());
      assertEquals(0, telemetry.getLastValue("/Vision/camerasReceiving", Integer.class));
    }
  }
}
