Import("env")

mock_src = env.File("test/mocks/ai_messy_mocks.cpp")
mock_obj = env.Object(
    target="$BUILD_DIR/mocks/ai_messy_mocks.o",
    source=mock_src,
)
env.Prepend(PIOBUILDFILES=[mock_obj])