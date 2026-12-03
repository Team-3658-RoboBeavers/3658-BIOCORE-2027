package frc.robot.subsystems;

import frc.robot.Constants;
import java.util.List;
import org.photonvision.PhotonCamera;
import org.photonvision.targeting.PhotonPipelineResult;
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
    // Monotonic, matching the drivetrain's timing checks, so ages can't jump if the clock is reset.
    // This is the loop time a batch arrived, for health only. Fusion must use each result's own
    // getTimestampSeconds(), converted to the drivetrain's time base.
    double now = Timer.getMonotonicTimestamp();
    for (CameraHealth camera : cameras) {
      // getAllUnreadResults() hands each result out only once, so this is the single place that
      // drains it; fusion must read the kept batch through getLatestResults().
      recordResults(camera, camera.camera.getAllUnreadResults(), now);
    }
    publishHealth(now);
  }

  /**
   * Results drained from one camera during the most recent {@link #updateInputs()}; empty when no
   * new frame arrived that loop. Unknown names return an empty list so a typo degrades to "no
   * vision" rather than crashing the robot loop. Any caller that feeds these into pose estimation
   * must stay behind {@code Constants.Vision.POSE_FUSION_VERIFIED}.
   */
  public List<PhotonPipelineResult> getLatestResults(String cameraName) {
    for (CameraHealth camera : cameras) {
      if (camera.camera.getName().equals(cameraName)) {
        return camera.latestResults;
      }
    }
    return List.of();
  }

  /** Test seam: same bookkeeping as {@link #updateInputs()} for one camera, by name. */
  void recordResults(String cameraName, List<PhotonPipelineResult> results, double nowSeconds) {
    for (CameraHealth camera : cameras) {
      if (camera.camera.getName().equals(cameraName)) {
        recordResults(camera, results, nowSeconds);
        return;
      }
    }
    throw new IllegalArgumentException("Unknown camera: " + cameraName);
  }

  private static void recordResults(
      CameraHealth camera, List<PhotonPipelineResult> results, double nowSeconds) {
    camera.latestResults = List.copyOf(results);
    if (!results.isEmpty()) {
      camera.lastFrameSeconds = nowSeconds;
    }
  }

  void publishHealth(double now) {
    int receivingCount = 0;
    for (CameraHealth camera : cameras) {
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

  /** True when the last frame (seconds, monotonic) is no older than {@link #STALE_SECONDS}. */
  static boolean isReceiving(double nowSeconds, double lastFrameSeconds) {
    return nowSeconds - lastFrameSeconds <= STALE_SECONDS;
  }

  /** Seconds since the last frame, or {@link #NO_FRAME_YET} if no frame has arrived. */
  static double frameAgeSeconds(double nowSeconds, double lastFrameSeconds) {
    return Double.isFinite(lastFrameSeconds) ? nowSeconds - lastFrameSeconds : NO_FRAME_YET;
  }

  private static final class CameraHealth {
    private final PhotonCamera camera;
    private final String processor;
    private double lastFrameSeconds = Double.NEGATIVE_INFINITY;
    private List<PhotonPipelineResult> latestResults = List.of();

    private CameraHealth(String cameraName, String processor) {
      camera = new PhotonCamera(cameraName);
      this.processor = processor;
    }
  }
}
