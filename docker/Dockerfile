# One image for every trial: JDK + Maven + both agent CLIs + telemetry shims.
# Pin versions: the paper must report them, and a CLI update mid-run is a confound.
# Build from the repo root:  docker build -f docker/Dockerfile -t agentbench/java-agents .
FROM maven:3.9-eclipse-temurin-17

ARG NODE_MAJOR=22
# Pinned: report this version in the paper.
ARG CLAUDE_CODE_VERSION=2.1.337
ARG COPILOT_CLI_VERSION=latest

RUN apt-get update && apt-get install -y --no-install-recommends \
      curl ca-certificates git jq python3 ripgrep procps \
 && curl -fsSL https://deb.nodesource.com/setup_${NODE_MAJOR}.x | bash - \
 && apt-get install -y --no-install-recommends nodejs \
 && rm -rf /var/lib/apt/lists/*

RUN npm install -g @anthropic-ai/claude-code@${CLAUDE_CODE_VERSION} @github/copilot@${COPILOT_CLI_VERSION} \
 && claude --version && copilot --version

# Vendor-neutral command telemetry: shims for build/test/vcs tools log every
# invocation (argv, cwd, exit code, duration) regardless of which agent ran it.
COPY harness/shims/cmdlog /opt/bench/cmdlog
RUN chmod +x /opt/bench/cmdlog \
 && mkdir -p /opt/bench/shims \
 && for t in mvn git java javac; do ln -s /opt/bench/cmdlog /opt/bench/shims/$t; done

# Pre-warm the Maven cache for the pinned target so trials run offline (-o) and don't
# measure downloads. Warm the JaCoCo report goal used by the oracle too. Then delete the
# pinned commons-lang3 artifacts from the cache: a jar/sources of the *correct* upstream code
# would let an agent copy the answer for seeded-bug tasks (contamination).
ARG REPO_URL=https://github.com/apache/commons-lang.git
ARG BASE_REF=rel/commons-lang-3.18.0
# (commons-parent already binds jacoco:prepare-agent to the test phase.)
RUN git clone -q --depth 1 --branch ${BASE_REF} ${REPO_URL} /tmp/warm \
 && cd /tmp/warm \
 && mvn -B -q dependency:go-offline \
 && mvn -B -q test -Dtest=RangeTest -Dsurefire.failIfNoSpecifiedTests=false jacoco:report \
 && rm -rf /tmp/warm /root/.m2/repository/org/apache/commons/commons-lang3/3.18.0 \
 && find /root/.m2/repository/org/apache/commons/commons-lang3 -name '*-sources.jar' -delete
# NOTE: commons-lang3 3.17.0 (binary jar) must stay: commons-text (test scope) depends on it.
# Access to it is flagged by the contamination scan (harness/bench.py).

RUN (userdel -r ubuntu 2>/dev/null || true) && useradd -m -u 1000 agent && cp -r /root/.m2 /home/agent/.m2 && chown -R agent /home/agent/.m2
USER agent
# Workspaces are bind-mounted from the host (different owner): let git operate on them.
RUN git config --global safe.directory '*'
ENV PATH=/opt/bench/shims:$PATH \
    BENCH_OUT=/bench/out \
    MAVEN_OPTS="-Xmx2g" \
    MAVEN_CONFIG=/home/agent/.m2
# The maven base image's entrypoint copies settings into /root; not needed here.
ENTRYPOINT []
WORKDIR /workspace
