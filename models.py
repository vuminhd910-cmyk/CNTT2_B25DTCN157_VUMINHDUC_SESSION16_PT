from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Enrollment(Base):
   
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    courses = relationship("Course",secondary="enrollments",back_populates="students" )

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    students = relationship( "Student", secondary="enrollments", back_populates="courses") 
    
# Vai trò của Khóa ngoại (ForeignKey) trong mối liên kết N-N:
# Vai trò: Khóa ngoại đóng vai trò là "chất keo" kỹ thuật để duy trì tính toàn vẹn tham chiếu. 
# Nó đảm bảo dữ liệu trong bảng trung gian luôn trỏ đúng đến các bản ghi tồn tại thực tế ở hai bảng gốc,
# ngăn chặn việc tạo ra các liên kết ko tồn tại.
# Foreign key bắt buộc phải được đặt ở bảng trung gian 
# back_populates là một cấu hình ở tầng ORM của SQLAlchemy nhằm thiết lập đồng bộ hóa hai chiều trên bộ nhớ RAM.
#  Nó trỏ tới tên thuộc tính (attribute name) của lớp Model đối ứng.
