package frc.robot.subsystems;

import frc.robot.Constants;
import java.util.List;
import org.photonvision.PhotonCamera;
import org.wpilib.command3.Mechanism;
import org.wpilib.system.Timer;
import org.wpilib.telemetry.Telemetry;

/**
 * Owns the four PhotonVision clients. Pose fusion is intentionally disabled until camera transforms
 * and the official 2027 field layout are verified.
 *
 * <p>Camera health is published every loop under {@code /Telemetry/Vision/} (WPILib's default
 * telemetry backend). Telemetry skips repeated identical values, so unchanged booleans and strings
 * cost almost nothing to log each loop.
 */
public class VisionSubsystem implements Mechanism, AutoCloseable {
  /** A camera counts as "receiving" if a frame arrived within this many seconds. */
  static final double STALE_SECONDS = 1.0;

  /** Published frame age when a camera has never delivered a frame since robot startup. */
  static final double NO_FRAME_YET = -1.0;

  static final String TELEMETRY_ROOT = "Vision/";

  private final List<CameraHealth> cameras =
      List.of(
          new CameraHealth(Constants.Vision.FRONT_NAME, "Orange Pi A"),
          new CameraHealth(Constants.Vision.REAR_NAME, "Orange Pi A"),
          new CameraHealth(Constants.Vision.LEFT_NAME, "Orange Pi B"),
          new CameraHealth(Constants.Vision.RIGHT_NAME, "Orange Pi B"));

  /** Drain unread camera results and publish health. Call once per loop, in every robot mode. */
  public void updateInputs() {
    double now = Timer.getTimestamp();
    int receivingCount = 0;
    for (CameraHealth camera : cameras) {
      if (!camera.camera.getAllUnreadResults().isEmpty()) {
        camera.lastFrameSeconds = now;
      }
      boolean receiving = isReceiving(now, camera.lastFrameSeconds);
      if (receiving) {
        receivingCount++;
      }
      String prefix = TELEMETRY_ROOT + camera.camera.getName() + "/";
      Telemetry.log(prefix + "receivingFrames", receiving);
      Telemetry.log(prefix + "frameAgeSeconds", frameAgeSeconds(now, camera.lastFrameSeconds));
      Telemetry.log(prefix + "processor", camera.processor);
    }
    Telemetry.log(TELEMETRY_ROOT + "camerasReceiving", receivingCount);
  }

  @Override
  public void close() {
    cameras.forEach(camera -> camera.camera.close());
  }

  public List<CameraStatus> getCameraStatuses() {
    double now = Timer.getTimestamp();
    return cameras.stream()
        .map(
            camera ->
                new CameraStatus(
                    camera.camera.getName(),
                    camera.processor,
                    isReceiving(now, camera.lastFrameSeconds)))
        .toList();
  }

  /** True when the last frame (seconds, WPILib timestamp) is no older than {@link #STALE_SECONDS}. */
  static boolean isReceiving(double nowSeconds, double lastFrameSeconds) {
    return nowSeconds - lastFrameSeconds <= STALE_SECONDS;
  }

  /** Seconds since the last frame, or {@link #NO_FRAME_YET} if no frame has arrived. */
  static double frameAgeSeconds(double nowSeconds, double lastFrameSeconds) {
    return Double.isFinite(lastFrameSeconds) ? nowSeconds - lastFrameSeconds : NO_FRAME_YET;
  }

  public record CameraStatus(String name, String processor, boolean receivingFrames) {}

  private static final class CameraHealth {
    private final PhotonCamera camera;
    private final String processor;
    private double lastFrameSeconds = Double.NEGATIVE_INFINITY;

    private CameraHealth(String cameraName, String processor) {
      camera = new PhotonCamera(cameraName);
      this.processor = processor;
    }
  }
}
