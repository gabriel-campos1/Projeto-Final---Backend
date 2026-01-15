from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from core.database import SessionLocal, engine, Base
from models.entities import *


# Configuração CORRETA do bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    Cria hash da senha de forma segura
    """
    # Garante que a senha não exceda 72 caracteres
    if len(password) > 72:
        password = password[:72]

    # Remove espaços em branco
    password = password.strip()

    return pwd_context.hash(password)


def seed_users(db: Session):
    """Cria usuários de exemplo"""
    print("👥 Criando usuários...")

    # Verifica se já existem usuários
    existing_users = db.query(User).count()
    if existing_users > 0:
        print(f"⚠️  Já existem {existing_users} usuários no banco. Pulando...")
        return db.query(User).all()

    users = [
        User(
            name="Administrador",
            email="admin@transporte.com",
            password=hash_password("admin123"),
            phone="(88) 99999-0001",
            role=UserRole.ADMIN,
            is_active=True
        ),
        User(
            name="João Responsável",
            email="joao@transporte.com",
            password=hash_password("resp123"),
            phone="(88) 99999-0002",
            role=UserRole.RESPONSIBLE,
            is_active=True
        ),
        User(
            name="Maria Silva",
            email="maria@exemplo.com",
            password=hash_password("senha123"),
            phone="(88) 99999-0003",
            role=UserRole.STUDENT,
            is_active=True
        ),
        User(
            name="Pedro Santos",
            email="pedro@exemplo.com",
            password=hash_password("senha123"),
            phone="(88) 99999-0004",
            role=UserRole.STUDENT,
            is_active=True
        ),
        User(
            name="Ana Costa",
            email="ana@exemplo.com",
            password=hash_password("senha123"),
            phone="(88) 99999-0005",
            role=UserRole.STUDENT,
            is_active=True
        ),
    ]

    db.add_all(users)
    db.commit()

    # Recarrega para pegar os IDs
    for user in users:
        db.refresh(user)

    print(f"✅ {len(users)} usuários criados!")
    return users


def seed_buses(db: Session):
    """Cria ônibus de exemplo"""
    print("🚌 Criando ônibus...")

    # Verifica se já existem ônibus
    existing = db.query(Bus).count()
    if existing > 0:
        print(f"⚠️  Já existem {existing} ônibus no banco. Pulando...")
        return db.query(Bus).all()

    buses = [
        Bus(
            plate="ABC-1234",
            capacity=44
        ),
        Bus(
            plate="XYZ-5678",
            capacity=50
        ),
        Bus(
            plate="DEF-9012",
            capacity=30
        ),
    ]

    db.add_all(buses)
    db.commit()

    for bus in buses:
        db.refresh(bus)

    print(f"✅ {len(buses)} ônibus criados!")
    return buses


def seed_routes(db: Session):
    """Cria rotas de exemplo"""
    print("🗺️  Criando rotas...")

    # Verifica se já existem rotas
    existing = db.query(Route).count()
    if existing > 0:
        print(f"⚠️  Já existem {existing} rotas no banco. Pulando...")
        return db.query(Route).all()

    routes = [
        Route(
            origin="Centro de Juazeiro",
            destination="UFCA Campus",
            is_active=True
        ),
        Route(
            origin="Lagoa Seca",
            destination="UFCA Campus",
            is_active=True
        ),
        Route(
            origin="Cariri Garden Shopping",
            destination="UFCA Campus",
            is_active=True
        ),
    ]

    db.add_all(routes)
    db.commit()

    for route in routes:
        db.refresh(route)

    print(f"✅ {len(routes)} rotas criadas!")
    return routes


def seed_travels(db: Session, buses, routes):
    """Cria viagens de exemplo"""
    print("🚍 Criando viagens...")

    # Verifica se já existem viagens
    existing = db.query(Travel).count()
    if existing > 0:
        print(f"⚠️  Já existem {existing} viagens no banco. Pulando...")
        return db.query(Travel).all()

    now = datetime.now()
    travels = [
        Travel(
            bus_id=buses[0].id,
            route_id=routes[0].id,
            date_time=now + timedelta(hours=1),
            status=TravelStatus.OPEN
        ),
        Travel(
            bus_id=buses[0].id,
            route_id=routes[0].id,
            date_time=now - timedelta(hours=2),
            status=TravelStatus.CLOSED
        ),
        Travel(
            bus_id=buses[1].id,
            route_id=routes[1].id,
            date_time=now + timedelta(hours=3),
            status=TravelStatus.OPEN
        ),
    ]

    db.add_all(travels)
    db.commit()

    for travel in travels:
        db.refresh(travel)

    print(f"✅ {len(travels)} viagens criadas!")
    return travels


def seed_attendances(db: Session, users, travels):
    """Cria presenças de exemplo"""
    print("✅ Criando presenças...")

    # Verifica se já existem presenças
    existing = db.query(Attendance).count()
    if existing > 0:
        print(f"⚠️  Já existem {existing} presenças no banco. Pulando...")
        return db.query(Attendance).all()

    # Filtra apenas estudantes
    students = [u for u in users if u.role == UserRole.STUDENT]

    if not students or not travels:
        print("⚠️  Sem estudantes ou viagens para criar presenças")
        return []

    attendances = [
        Attendance(
            student_id=students[0].id,
            travel_id=travels[1].id,
            status=AttendanceStatus.CONFIRMED,
            confirmed_at=datetime.now(),
            is_waitlist=False
        ),
        Attendance(
            student_id=students[1].id,
            travel_id=travels[1].id,
            status=AttendanceStatus.CONFIRMED,
            confirmed_at=datetime.now(),
            is_waitlist=False
        ),
        Attendance(
            student_id=students[2].id,
            travel_id=travels[0].id,
            status=AttendanceStatus.PENDING,
            confirmed_at=None,
            is_waitlist=False
        ),
    ]

    db.add_all(attendances)
    db.commit()

    print(f"✅ {len(attendances)} presenças criadas!")
    return attendances


def main():
    """Função principal de seed"""
    print("🌱 Iniciando o semeio de dados...\n")

    # Cria todas as tabelas
    Base.metadata.create_all(bind=engine)

    # Cria sessão do banco
    db = SessionLocal()

    try:
        # Semeia os dados na ordem correta
        users = seed_users(db)
        buses = seed_buses(db)
        routes = seed_routes(db)
        travels = seed_travels(db, buses, routes)
        attendances = seed_attendances(db, users, travels)

        print("\n" + "=" * 50)
        print("🎉 SEMEIO CONCLUÍDO COM SUCESSO!")
        print("=" * 50)
        print(f"\n📊 Resumo:")
        print(f"   • {len(users)} usuários")
        print(f"   • {len(buses)} ônibus")
        print(f"   • {len(routes)} rotas")
        print(f"   • {len(travels)} viagens")
        print(f"   • {len(attendances)} presenças")

        print("\n🔐 Credenciais de acesso:")
        print("   👤 Admin:        admin@transporte.com / admin123")
        print("   👨 Responsável:  joao@transporte.com / resp123")
        print("   🎓 Aluno:        maria@exemplo.com / senha123")
        print("\n" + "=" * 50)

    except Exception as e:
        print(f"\n❌ ERRO ao semear dados: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()