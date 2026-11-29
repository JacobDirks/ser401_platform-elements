import os

Import("env")

mock_src = os.path.join("test", "mocks", "ai_messy_mocks.cpp")
mock_obj = env.Object(
    target=os.path.join("$BUILD_DIR", "mocks", "ai_messy_mocks.o"),
    source=mock_src,
)

# Ensure the object is built and passed to the linker for both build and test targets
env.Depends("$BUILD_DIR/${PROGNAME}$PROGSUFFIX", mock_obj)
env.Append(LINKFLAGS=[env.GetBuildPath(mock_obj)])