# ==========================================
# Giai đoạn 1: Build file JAR từ mã nguồn
# ==========================================
FROM maven:3.9.6-eclipse-temurin-17-alpine AS build
WORKDIR /app

# Copy pom.xml và tải dependencies trước để tận dụng Docker cache
COPY pom.xml .
RUN mvn dependency:go-offline -B

# Copy toàn bộ mã nguồn và build ứng dụng (bỏ qua unit test để build nhanh hơn)
COPY src ./src
RUN mvn clean package -DskipTests

# ==========================================
# Giai đoạn 2: Runtime image siêu nhẹ
# ==========================================
FROM eclipse-temurin:17-jre-alpine
WORKDIR /app

# Tạo non-root user để tăng tính bảo mật
RUN addgroup -S appgroup && adduser -S appuser -G appgroup
USER appuser

# Copy file jar từ giai đoạn build
COPY --from=build /app/target/*.jar app.jar

# Biến môi trường mặc định (Render/Koyeb sẽ tự động truyền PORT)
ENV PORT=8080

# Cấu hình tối ưu bộ nhớ JVM để chạy mượt trong giới hạn 512MB RAM của Free tier
ENV JAVA_OPTS="-Xmx384m -Xms128m -XX:+UseSerialGC -XX:MaxRAMPercentage=75.0"

EXPOSE 8080

# Chạy ứng dụng
ENTRYPOINT ["sh", "-c", "java $JAVA_OPTS -jar app.jar"]
